from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
import os

def create_presentation():
    # Create presentation
    prs = Presentation()
    
    # Define slide layouts
    title_slide_layout = prs.slide_layouts[0]
    bullet_slide_layout = prs.slide_layouts[1]
    blank_slide_layout = prs.slide_layouts[6]
    
    # SLIDE 1: Title
    slide = prs.slides.add_slide(title_slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    
    title.text = "SportSense AI"
    subtitle.text = "Machine Learning in Sports: Player Tracking and Analysis System\nDemocratizing sports analytics through Computer Vision"
    
    # SLIDE 2: Project Overview & Objectives
    slide = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]
    
    title_shape.text = "Project Overview & Methodology"
    tf = body_shape.text_frame
    tf.text = "What I did in this project:"
    
    p = tf.add_paragraph()
    p.text = "Developed a real-time player tracking web application tailored for sports analysts."
    p = tf.add_paragraph()
    p.text = "Replaced expensive proprietary systems (like SportVU) with an accessible Python-based open-source solution."
    p = tf.add_paragraph()
    p.text = "Implemented a decoupled backend (object detection & metric aggregation) and frontend (interactive Streamlit UI)."
    p = tf.add_paragraph()
    p.text = "Integrated comprehensive video analytics calculating unique players, tracking trajectories, and player density."
    
    # SLIDE 3: The ML Process & Models Used
    slide = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]
    
    title_shape.text = "The Machine Learning Process & Models"
    tf = body_shape.text_frame
    tf.text = "Model Architecture:"
    
    p = tf.add_paragraph()
    p.text = "Utilized Ultralytics YOLOv8 (You Only Look Once), a state-of-the-art Single-Shot Object Detection model."
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Data & Training: The core object detection relies on YOLOv8 pre-trained on the comprehensive COCO dataset (transfer learning for human detection). No manual training from scratch was required, resulting in a highly cost-efficient approach."
    p.level = 1
    
    p = tf.add_paragraph()
    p.text = "Inference Pipeline:"
    
    p = tf.add_paragraph()
    p.text = "User uploads raw MP4 video which is processed chronologically frame-by-frame."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "YOLO inference is run to establish Bounding Boxes for each entity."
    p.level = 1
    p = tf.add_paragraph()
    p.text = "Persistence ID tracking maintains identities across occlusion utilizing optical tensor matching."
    p.level = 1
    
    # SLIDE 4: Code Implementation - Backend
    slide = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]
    
    title_shape.text = "Backend Implementation (logic.py)"
    tf = body_shape.text_frame
    tf.text = "Encapsulating the YOLO Model:"
    
    p = tf.add_paragraph()
    p.text = "class PlayerTracker:\n    def __init__(self, model_path='yolov8n.pt'):\n        self.model = YOLO(model_path)\n\n    def process_video(self, video_path, confidence=0.5):\n        cap = cv2.VideoCapture(video_path)\n        while cap.isOpened():\n            ret, frame = cap.read()\n            # Run tracking with ID persistence\n            results = self.model.track(frame, persist=True, conf=confidence)\n            # Accumulate analytics data..."
    p.font.size = Pt(14)
    p.font.name = 'Courier New'
    
    # SLIDE 5: Code Implementation - Frontend
    slide = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]
    
    title_shape.text = "Automated Frontend (app.py)"
    tf = body_shape.text_frame
    tf.text = "Building the 'Premium' UI:"
    
    p = tf.add_paragraph()
    p.text = "import streamlit as st\nimport logic\n\n# Configure dark mode aesthetic via CSS Injection\nst.markdown('<style> .main { background-color: #0e1117;}... ', unsafe_allow_html=True)\n\nuploaded_file = st.file_uploader('Choose a video...', type=['mp4'])\nif uploaded_file is not None:\n    output_path, df_stats = tracker.process_video(tfile.name)\n    st.video(output_path)\n    st.dataframe(df_stats)"
    p.font.size = Pt(14)
    p.font.name = 'Courier New'
    
    # SLIDE 6: Interface Demonstration 1
    slide = prs.slides.add_slide(title_slide_layout)
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "User Interface Analysis"
    subtitle.text = ""
    
    # Insert screenshot if it exists
    img_path1 = "ScreenShots/Screenshot 2026-02-01 011021.png"
    if os.path.exists(img_path1):
        # Position image below title
        slide.shapes.add_picture(img_path1, Inches(1), Inches(2), width=Inches(8))
    
    # SLIDE 7: Conclusion
    slide = prs.slides.add_slide(bullet_slide_layout)
    shapes = slide.shapes
    title_shape = shapes.title
    body_shape = shapes.placeholders[1]
    
    title_shape.text = "Evaluation & Conclusion"
    tf = body_shape.text_frame
    tf.text = "Key Takeaways:"
    
    p = tf.add_paragraph()
    p.text = "The SportSense AI tracking system provides immense value by proving that professional-grade analytics can be achieved cost-effectively using YOLOv8."
    p = tf.add_paragraph()
    p.text = "Performance: Nano models execute quickly on CPU allowing fast feedback loops, whereas Medium models capture challenging depth metrics."
    p = tf.add_paragraph()
    p.text = "Future Work: Incorporating multi-camera triangulation algorithms and behavior recognition heuristics."
    
    prs.save('SportSense_AI_Viva_Presentation.pptx')
    print("Presentation created successfully as SportSense_AI_Viva_Presentation.pptx")

if __name__ == '__main__':
    create_presentation()
