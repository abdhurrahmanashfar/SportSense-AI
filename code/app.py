import streamlit as st
import tempfile
import os
import pandas as pd
import logic
from PIL import Image

# Page Config
st.set_page_config(
    page_title="SportSense AI",
    page_icon="⚽",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for "Premium" feel
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;500;800&family=Inter:wght@400;500;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    /* Premium App Background */
    .stApp {
        background: radial-gradient(circle at top right, #111424, #07070a, #07070a);
    }
    
    /* Primary Button Styling */
    .stButton>button {
        width: 100%;
        background: linear-gradient(135deg, #00E6FF 0%, #0073E6 100%);
        color: #ffffff;
        border-radius: 12px;
        height: 3.2em;
        font-weight: 700;
        border: none;
        box-shadow: 0 4px 15px rgba(0, 230, 255, 0.3);
        transition: all 0.3s ease;
        letter-spacing: 0.5px;
    }
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 20px rgba(0, 230, 255, 0.5);
        border: none;
        color: white;
    }
    .stButton>button:active {
        transform: translateY(1px);
    }
    
    /* Typography */
    h1 {
        font-family: 'Outfit', sans-serif;
        font-weight: 800;
        background: linear-gradient(135deg, #00E6FF, #AB00FF);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        letter-spacing: -1px;
        margin-bottom: 20px;
    }
    h2, h3 {
        font-family: 'Outfit', sans-serif;
        color: #f0f2f6;
        font-weight: 500;
    }
    
    /* Metric Widgets / Glassmorphism */
    .metric-card {
        background: rgba(30, 31, 45, 0.6);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        padding: 24px;
        border-radius: 16px;
        border: 1px solid rgba(255, 255, 255, 0.05);
        border-left: 6px solid #00E6FF;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.2);
        transition: transform 0.3s ease, box-shadow 0.3s ease;
    }
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 12px 40px 0 rgba(0, 230, 255, 0.15);
    }
    .metric-card h3 {
        font-size: 1rem;
        color: #a0a0b0;
        margin-bottom: 8px;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
    .metric-card h1 {
        font-size: 2.5rem;
        margin: 0;
        text-shadow: 0 0 20px rgba(0, 230, 255, 0.3);
    }
    
    /* File Uploader tweaks */
    [data-testid="stFileUploadDropzone"] {
        border-radius: 16px;
        border: 2px dashed rgba(0, 230, 255, 0.4);
        background: rgba(0, 230, 255, 0.03);
        transition: all 0.3s ease;
    }
    [data-testid="stFileUploadDropzone"]:hover {
        border-color: #00E6FF;
        background: rgba(0, 230, 255, 0.08);
    }
    
    /* Sidebar customization */
    [data-testid="stSidebar"] {
        background: rgba(15, 16, 25, 0.95);
        border-right: 1px solid rgba(255, 255, 255, 0.05);
    }
    </style>
    """, unsafe_allow_html=True)

# Application Header
st.title("⚡ SportSense AI")
st.markdown("### Next-Gen Computer Vision for Sports Analytics")
st.markdown("---")

# Sidebar
with st.sidebar:
    st.image("https://img.icons8.com/color/96/000000/football2.png", width=100)
    st.header("Control Panel")
    
    st.write("Upload a sports video to analyze player movements and detect anomalies using YOLOv8.")
    
    confidence = st.slider("Detection Confidence", min_value=0.1, max_value=1.0, value=0.5, step=0.05)
    model_type = st.selectbox("Model Version", ["YOLOv8 Nano (Fast)", "YOLOv8 Medium (Accurate)"])
    frame_skip = st.slider(
        "Frame Skip",
        min_value=1, max_value=10, value=3, step=1,
        help="Process every Nth frame. Higher = faster analysis, slightly less smooth output."
    )
    
    st.info("💡 Tip: Frame Skip=3 gives ~3× speed-up with minimal quality loss.")

# Main Layout
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("🎥 Video Input")
    uploaded_file = st.file_uploader("Choose a video file...", type=["mp4", "mov", "avi"])
    st.warning("⚠️ High-res/Large videos may crash the browser! We recommend 720p clips under 2 minutes.")

    if uploaded_file is not None:
        # Save uploaded file to temp with chunked writing to manage memory
        tfile = tempfile.NamedTemporaryFile(delete=False, suffix='.mp4') 
        # Streamlit's uploaded_file is a BytesIO-like object.
        # Although it's already in RAM, writing it in chunks is safer practice.
        tfile.write(uploaded_file.getbuffer())
        tfile.close() # Close properly before reading
        
        st.video(tfile.name)
        
        if st.button("🚀 Analyze Video"):
            with st.status("Processing video...", expanded=True) as status:
                st.write("Loading Model...")
                tracker = logic.PlayerTracker(model_path='yolov8n.pt' if "Nano" in model_type else 'yolov8m.pt')
                
                st.write("Tracking Players...")
                my_bar = st.progress(0, text="Initializing...")
                
                def update_progress(current, total):
                    percent = int((current / total) * 100)
                    my_bar.progress(min(percent, 100), text=f"Processing Frame {current}/{total} ({percent}%)")
                
                output_path, df_stats = tracker.process_video(tfile.name, confidence=confidence, progress_callback=update_progress, frame_skip=frame_skip)
                
                st.write("Rendering Output...")
                my_bar.empty() # Remove bar when done
                status.update(label="Analysis Complete!", state="complete", expanded=False)
            
            # Display Results
            st.success("Analysis finished successfully!")
            
            st.subheader("Results")
            # Note: Streamlit sometimes has issues playing raw .mp4v from opencv directly in browser.
            # Ideally we would re-encode to H264 with ffmpeg, but standard opencv mp4 often works or user can download.
            st.video(output_path)
            
            st.session_state['stats'] = df_stats
            st.session_state['output_path'] = output_path

with col2:
    st.subheader("📊 Live Analytics")
    
    if 'stats' in st.session_state:
        df = st.session_state['stats']
        
        # Metrics
        total_frames = df['Frame'].max() if not df.empty else 0
        unique_players = df['Track ID'].nunique() if not df.empty and 'Track ID' in df else 0
        avg_players = df.groupby('Frame')['Track ID'].count().mean() if not df.empty else 0
        
        st.markdown(f"""
        <div class="metric-card">
            <h3>Total Frames</h3>
            <h1>{total_frames}</h1>
        </div>
        <br>
        <div class="metric-card" style="border-left-color: #FF914D;">
            <h3>Unique Players Detected</h3>
            <h1>{unique_players}</h1>
        </div>
        <br>
        <div class="metric-card" style="border-left-color: #00CC96;">
            <h3>Avg Players / Frame</h3>
            <h1>{avg_players:.1f}</h1>
        </div>
        """, unsafe_allow_html=True)
        
        st.write("### Data Preview")
        st.dataframe(df.head(10), use_container_width=True)
        
        st.download_button(
            label="Download Tracking Data (CSV)",
            data=df.to_csv(index=False).encode('utf-8'),
            file_name='player_tracking_stats.csv',
            mime='text/csv',
        )
    else:
        st.info("Upload and process a video to see analytics.")

# Footer
st.markdown("---")
st.markdown("© 2026 SportSense AI | Developed for BSc Data Science By Abdhurrahman Ashfarul")
