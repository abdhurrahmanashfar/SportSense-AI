from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
import os

def create_presentation():
    prs = Presentation()
    
    # Define colors
    bg_dark = RGBColor(14, 17, 23)        # #0E1117 (Streamlit dark)
    bg_card = RGBColor(38, 39, 48)        # #262730
    red_accent = RGBColor(255, 75, 75)    # #FF4B4B
    text_white = RGBColor(250, 250, 250)  # #FAFAFA
    text_grey = RGBColor(200, 200, 200)
    bg_blue = RGBColor(20, 50, 90)        # A nice deep blue for variation
    bg_green = RGBColor(15, 60, 40)       # Deep green for variation

    title_slide_layout = prs.slide_layouts[0]
    bullet_slide_layout = prs.slide_layouts[1]
    blank_slide_layout = prs.slide_layouts[6]

    def set_bg(slide, rgb_color):
        bg = slide.background
        fill = bg.fill
        fill.solid()
        fill.fore_color.rgb = rgb_color

    def format_title(shape, text, rgb_color=red_accent):
        shape.text = text
        for paragraph in shape.text_frame.paragraphs:
            paragraph.alignment = PP_ALIGN.LEFT
            for run in paragraph.runs:
                run.font.bold = True
                run.font.color.rgb = rgb_color

    def format_body(shape, text, rgb_color=text_white):
        shape.text = text
        for paragraph in shape.text_frame.paragraphs:
            for run in paragraph.runs:
                run.font.color.rgb = rgb_color

    def add_bullet(shape, text, level=0, rgb_color=text_white, bold=False):
        p = shape.text_frame.add_paragraph()
        p.text = text
        p.level = level
        for run in p.runs:
            run.font.color.rgb = rgb_color
            if bold:
                run.font.bold = True

    # SLIDE 1: Title
    slide = prs.slides.add_slide(title_slide_layout)
    set_bg(slide, bg_dark)
    title = slide.shapes.title
    title.text = "SportSense AI"
    title.text_frame.paragraphs[0].runs[0].font.color.rgb = red_accent
    
    subtitle = slide.placeholders[1]
    subtitle.text = "Machine Learning in Sports: Player Tracking and Analysis System\nBSc Data Science Final Project"
    for p in subtitle.text_frame.paragraphs:
        for r in p.runs:
            r.font.color.rgb = text_white

    # SLIDE 2: Introduction & Motivation
    slide = prs.slides.add_slide(bullet_slide_layout)
    set_bg(slide, bg_card)
    format_title(slide.shapes.title, "1. Introduction & Motivation", text_white)
    body = slide.placeholders[1]
    body.text = ""
    add_bullet(body, "Sports analytics has traditionally relied on expensive enterprise hardware (e.g., STATS SportVU).", rgb_color=text_grey)
    add_bullet(body, "Amateur and grassroots teams lack access to this heavy optical infrastructure.", rgb_color=text_grey)
    add_bullet(body, "Motivation: Democratize tracking by utilizing standard videos combined with real-time AI and open-source frameworks.", rgb_color=text_white, bold=True)

    # SLIDE 3: Project Objectives
    slide = prs.slides.add_slide(bullet_slide_layout)
    set_bg(slide, bg_blue)
    format_title(slide.shapes.title, "2. Project Objectives")
    body = slide.placeholders[1]
    body.text = ""
    add_bullet(body, "Research existing CV and ML techniques for player detection.")
    add_bullet(body, "Implement YOLOv8 object detection to identify players.")
    add_bullet(body, "Develop a real-time statistical engine for tracking KPIs.")
    add_bullet(body, "Build a 'Premium' frontend UI using Streamlit for coaches to easily upload and review data.")

    # SLIDE 4: System Architecture
    slide = prs.slides.add_slide(bullet_slide_layout)
    set_bg(slide, bg_dark)
    format_title(slide.shapes.title, "3. System Overview & Architecture")
    body = slide.placeholders[1]
    body.text = ""
    add_bullet(body, "Decoupled Architecture:", bold=True)
    add_bullet(body, "Frontend (View): Streamlit handles the Video Upload, Parameter Configuration (Confidence), and Metrics Dashboard.", level=1, rgb_color=text_grey)
    add_bullet(body, "Backend (Controller/Model): logic.py runs the OpenCV ingestion and YOLOv8 inference engine.", level=1, rgb_color=text_grey)
    add_bullet(body, "Storage: Utilizes temporal filesystem passing to prevent massive RAM memory leaks during chunking.", level=1, rgb_color=text_grey)

    # SLIDE 5: The Machine Learning Process
    slide = prs.slides.add_slide(bullet_slide_layout)
    set_bg(slide, bg_green)
    format_title(slide.shapes.title, "4. The ML Process")
    body = slide.placeholders[1]
    body.text = ""
    add_bullet(body, "Step 1: Frame Extraction from raw MP4 video streams.", bold=True)
    add_bullet(body, "Step 2: Single-Shot Inference. The frame is evaluated through the Neural Network establishing [X, Y, W, H] bounding boxes.", bold=True)
    add_bullet(body, "Step 3: Object Tracking. An algorithmic ID persistency matrix matches object tensors across frames, maintaining a continuous 'Track ID' despite short occlusions.", bold=True)

    # SLIDE 6: Dataset & Pre-Trained Models
    slide = prs.slides.add_slide(bullet_slide_layout)
    set_bg(slide, bg_card)
    format_title(slide.shapes.title, "5. Dataset & Training Methodology")
    body = slide.placeholders[1]
    body.text = ""
    add_bullet(body, "Model Foundation: Ultralytics YOLOv8.")
    add_bullet(body, "Training Method: Transfer Learning.")
    add_bullet(body, "Dataset Source: The core weights are pre-trained on the comprehensive COCO (Common Objects in Context) dataset. This guarantees high general-purpose accuracy for detecting 'persons' without needing thousands of manual annotations locally.", level=1, rgb_color=text_grey)
    add_bullet(body, "User Data: Inference is run entirely dynamically on datasets (videos) provided by the user.", level=1, rgb_color=text_grey)

    # SLIDE 7: Backend Implementation (logic.py)
    slide = prs.slides.add_slide(blank_slide_layout)
    set_bg(slide, bg_dark)
    tb = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(1))
    format_title(tb, "6. Core Backend Code (logic.py)", red_accent)
    code_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(5))
    code_frame = code_box.text_frame
    code_frame.text = "class PlayerTracker:\n    def __init__(self, model_path='yolov8n.pt'):\n        self.model = YOLO(model_path)\n\n    def process_video(self, video_path, confidence=0.5):\n        cap = cv2.VideoCapture(video_path)\n        while cap.isOpened():\n            ret, frame = cap.read()\n            results = self.model.track(frame, persist=True, conf=confidence)\n            if results[0].boxes and results[0].boxes.id is not None:\n                # Extrapolate IDs\n                track_ids = results[0].boxes.id.int().cpu()"
    for p in code_frame.paragraphs:
        for r in p.runs:
            r.font.name = 'Courier New'
            r.font.size = Pt(14)
            r.font.color.rgb = RGBColor(100, 255, 100) # Matrix green code!

    # SLIDE 8: Frontend Framework (app.py)
    slide = prs.slides.add_slide(blank_slide_layout)
    set_bg(slide, bg_dark)
    tb = slide.shapes.add_textbox(Inches(0.5), Inches(0.5), Inches(9), Inches(1))
    format_title(tb, "7. UI Implementation (app.py)", red_accent)
    code_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(5))
    code_frame = code_box.text_frame
    code_frame.text = "import streamlit as st\nimport logic\n\n# Configure Dark Theme CSS\nst.markdown('<style>.main{background-color: #0e1117;}</style>', unsafe_allow_html=True)\n\nuploaded_file = st.file_uploader('Upload Video:', type=['mp4'])\nif uploaded_file is not None:\n    tfile.write(uploaded_file.getbuffer())\n    \n    tracker = logic.PlayerTracker(model_path='yolov8n.pt')\n    out_path, stats = tracker.process_video(tfile.name)\n    st.video(out_path)\n    st.dataframe(stats)"
    for p in code_frame.paragraphs:
        for r in p.runs:
            r.font.name = 'Courier New'
            r.font.size = Pt(14)
            r.font.color.rgb = RGBColor(100, 200, 255) # Light blue code

    # SLIDE 9: User Interface Demonstration
    slide = prs.slides.add_slide(title_slide_layout)
    set_bg(slide, bg_card)
    slide.shapes.title.text = "8. System Architecture Visualization"
    slide.shapes.title.text_frame.paragraphs[0].runs[0].font.color.rgb = text_white
    img_path1 = "ScreenShots/Screenshot 2026-02-01 011021.png"
    if os.path.exists(img_path1):
        slide.shapes.add_picture(img_path1, Inches(1), Inches(2), width=Inches(8))

    # SLIDE 10: Live Analytics Demonstration
    slide = prs.slides.add_slide(title_slide_layout)
    set_bg(slide, bg_blue)
    slide.shapes.title.text = "9. Active Dashboard Metrics"
    slide.shapes.title.text_frame.paragraphs[0].runs[0].font.color.rgb = text_white
    img_path2 = "ScreenShots/Screenshot 2026-02-01 011143.png"
    if os.path.exists(img_path2):
        slide.shapes.add_picture(img_path2, Inches(1), Inches(2), width=Inches(8))

    # SLIDE 11: Technologies & Feasibility
    slide = prs.slides.add_slide(bullet_slide_layout)
    set_bg(slide, bg_card)
    format_title(slide.shapes.title, "10. Technologies & Feasibility")
    body = slide.placeholders[1]
    body.text = ""
    add_bullet(body, "Core Stack: Python 3.10+, Pandas, Ultralytics YOLOv8, OpenCV, Streamlit.")
    add_bullet(body, "Cost Feasibility: Extremely High. Complete evasion of recurring cloud SaaS fees through local deployment.")
    add_bullet(body, "Time Feasibility: High. Leveraging Transfer Learning saved months of raw image-annotation required by bespoke CNNs.")

    # SLIDE 12: Why the System is Useful for Others
    slide = prs.slides.add_slide(bullet_slide_layout)
    set_bg(slide, bg_blue)
    format_title(slide.shapes.title, "11. Why SportSense AI is Useful")
    body = slide.placeholders[1]
    body.text = ""
    add_bullet(body, "Cost-Effective Analysis: Eliminates the need for expensive hardware investments.", bold=True)
    add_bullet(body, "Accessibility for Grassroots: Amateur clubs and schools can use standard video footage (smartphones/action cams) to gain professional-level insights.", rgb_color=text_grey)
    add_bullet(body, "Performance Benchmarking: Coaches can quantify player statistics, heatmaps, and movement patterns to make data-driven decisions.")
    add_bullet(body, "Tactical Improvement: Helps in understanding spatial positioning and team formations during matches.", rgb_color=text_grey)

    # SLIDE 13: How Users Can Use the System
    slide = prs.slides.add_slide(bullet_slide_layout)
    set_bg(slide, bg_card)
    format_title(slide.shapes.title, "12. How to Use the System")
    body = slide.placeholders[1]
    body.text = ""
    add_bullet(body, "Step 1: Record Match Footage - Capture the game using any standard camera from a stable vantage point.", bold=True)
    add_bullet(body, "Step 2: Upload Video - Access the Streamlit web dashboard and easily upload the .mp4 file.", bold=True)
    add_bullet(body, "Step 3: Configure Settings - Adjust the AI model complexity and detection confidence via the UI sliders.", level=1, rgb_color=text_grey)
    add_bullet(body, "Step 4: Process and Analyze - The backend automatically extracts frames, runs YOLO tracking, and renders output metrics.", bold=True)
    add_bullet(body, "Step 5: Review Insights - Export the resulting statistical tables and watch the annotated video playback.", level=1, rgb_color=text_grey)

    # SLIDE 14: Evaluation & Conclusion
    slide = prs.slides.add_slide(bullet_slide_layout)
    set_bg(slide, bg_dark)
    format_title(slide.shapes.title, "13. Evaluation & Future Work")
    body = slide.placeholders[1]
    body.text = ""
    add_bullet(body, "Conclusion: Built a highly accessible, rapid prototype capable of replacing expensive optical systems for grassroots amateur sports.")
    add_bullet(body, "Evaluation: Achieved real-time analytics scaling across CPU/GPU using the dynamic Nano/Medium model switching. Interface is intuitive and premium-styled.")
    add_bullet(body, "Limitations: Single-camera optics suffer during thick occlusions resulting in dropped IDs.", rgb_color=text_grey)
    add_bullet(body, "Future Enhancements: Triangulating multi-camera inputs and defining specific heuristic bounds for behavior recognition (e.g. fouls).")

    prs.save('SportSense_Viva_Final_Colorful.pptx')

if __name__ == '__main__':
    create_presentation()
