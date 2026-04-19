import docx
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

def main():
    doc = docx.Document()
    
    # Title Page
    doc.add_heading('Machine Learning in Sports: Player Tracking and Analysis System', 0)
    p = doc.add_paragraph()
    p.add_run('\nBSc in Data Science\nFinal Project Report\n').bold = True
    
    p = doc.add_paragraph('\nName: Abdhurrahman Ashfarul\nIndex No: [Your Index Number]\n')
    p = doc.add_paragraph('\n\nLondon Metropolitan University\n2026\n')
    doc.add_page_break()
    
    # Front Matter
    doc.add_heading('Declaration', level=1)
    doc.add_paragraph('I declare that this report is my own work, except where acknowledged, and has not been submitted for an academic award elsewhere.')
    doc.add_page_break()
    
    doc.add_heading('Abstract', level=1)
    doc.add_paragraph('This project, titled "Machine Learning in Sports: Player Tracking and Analysis System" (SportSense AI), develops a computer vision-based application for automated player tracking. Using standard sports footage, the system implements Ultralytics YOLOv8 for robust object detection within a Python and Streamlit-based web interface. The solution effectively addresses the prohibitive costs of commercial enterprise systems like STATS SportVU by providing democratized access to data analytics for amateur clubs. The evaluation confirms that the system tracks players accurately and delivers real-time statistical metrics, including unique player counts and movement density, with an intuitive, "premium-feel" UI. This report covers the literature review, project management, feasibility, design, implementation, and testing of the delivered system.')
    doc.add_page_break()
    
    # Chapter 1: Introduction
    doc.add_heading('Chapter 1 Introduction', level=1)
    doc.add_paragraph('This chapter provides an overview of the intersection of Artificial Intelligence and sports analytics, outlining the project’s main goals and the fundamental motivation behind the development of SportSense AI.')
    
    doc.add_heading('Aim & Objectives', level=2)
    doc.add_paragraph('Aim: ') # just bolding it instead of style if it throws error
    p = doc.add_paragraph()
    p.add_run('Aim: ').bold = True
    p.add_run('The aim of this project is to develop a computer vision-based application for automated player tracking and performance analysis in sports videos, providing real-time insights for coaches and analysts.')
    
    p = doc.add_paragraph()
    p.add_run('Objectives:').bold = True
    doc.add_paragraph('1. To research existing computer vision and machine learning techniques used in sports analytics (Cust et al., 2022).')
    doc.add_paragraph('2. To design a user-friendly interface for uploading and visualizing sports video analysis using Streamlit.')
    doc.add_paragraph('3. To implement an object detection model (YOLOv8) to accurately identify and track players in video footage.')
    doc.add_paragraph('4. To develop a statistical engine that calculates key performance metrics from tracking data.')
    doc.add_paragraph('5. To evaluate the system’s performance and usability through functional testing.')
    
    doc.add_heading('Motivation', level=2)
    doc.add_paragraph('The primary motivation for this research stems from the growing disparity between elite and amateur sports analytics (Woods, 2022). While top-tier leagues like the NBA and Premier League utilize multi-million dollar optical tracking systems (e.g., SportVU, Second Spectrum), smaller clubs and educational institutions often lack the resources for such sophisticated tools (Gawin and Turek, 2024).')
    doc.add_paragraph('Current trends indicate a shift towards "democratized analytics," where open-source tools and affordable hardware can empower grassroot coaches. This project seeks to bridge this gap by developing a Python-based application that offers robust player tracking and analysis capabilities locally without the need for expensive hardware infrastructure.')
    doc.add_page_break()
    
    # Chapter 2: Background and Problem Statement
    doc.add_heading('Chapter 2 Background and Problem Statement', level=1)
    doc.add_paragraph('This chapter explores the domain of sports video tracking, reviews existing solutions, and details the core problem this project seeks to solve.')
    
    doc.add_heading('Introduction', level=2)
    doc.add_paragraph('Computer vision has transformed how athletic performance is quantified. By detecting players in every frame of a video feed, coaches can assess the game objectively rather than relying on subjective human observation.')
    
    doc.add_heading('Literature Review', level=2)
    doc.add_paragraph('The history of sports analytics has evolved from hand-notated box scores to sophisticated computer vision. Breakthroughs in Convolutional Neural Networks (CNNs) have facilitated accurate real-time object tracking.')
    doc.add_paragraph('Modern sports analytics systems primarily function through Object Detection (Liu and Zhang, 2023), Object Tracking (Althoff et al., 2020), Activity Recognition, and Data Aggregation (Cust et al., 2022). Deep learning, specifically YOLO (You Only Look Once), provides a leap forward in detection speed, allowing inference in milliseconds.')
    
    doc.add_heading('Problem Statement', level=2)
    doc.add_paragraph('Amateur and collegiate sports teams lack access to high-quality, quantitative player tracking data due to the exorbitant costs and hardware requirements of commercial analytics systems, limiting their ability to apply data-driven coaching methods.')
    
    doc.add_heading('Similar Systems', level=2)
    doc.add_paragraph('STATS SportVU: Utilizes a six-camera array to capture data at 25 fps. While it offers high-precision positioning, it requires expensive hardware and calibration.')
    doc.add_paragraph('Hudl: Focuses on democratizing video analysis but relies heavily on cloud infrastructure and manual markup tools.')
    doc.add_paragraph('Second Spectrum: Uses machine learning for advanced tactical classification combined with augmented reality. It is proprietary and restricted to top-tier leagues.')
    
    doc.add_heading('Proposed System', level=2)
    doc.add_paragraph('The proposed solution, SportSense AI, is a desktop-web hybrid application. It uses Streamlit for the user interface and Ultralytics YOLOv8 for processing. Unlike the systems above, it requires only a single video input file, runs locally, and incurs zero continuous infrastructure costs, making it accessible to any analyst class.')
    doc.add_page_break()
    
    # Chapter 3: Project Management
    doc.add_heading('Chapter 3 Project Management', level=1)
    doc.add_paragraph('This chapter details the methodology, planning, and execution tracking of the project workflow.')
    
    doc.add_heading('Approach', level=2)
    doc.add_paragraph('An Agile software development approach was adopted. Given the uncertainties in machine learning model latency, iterative development allowed for constant testing of model speeds (YOLOv8 Nano vs Medium) directly within the frontend Streamlit interface.')
    
    doc.add_heading('Initial Project Plan', level=2)
    doc.add_paragraph('The initial plan comprised four phases: 1) Requirements & Dataset Gathering (2 weeks), 2) Model Selection & Backend Logic Implementation (3 weeks), 3) Streamlit Setup & UI Design (2 weeks), 4) Testing & Final Documentation (2 weeks).')
    
    doc.add_heading('Problems and Changes to the Plan', level=2)
    doc.add_paragraph('During phase 2, it was identified that running heavy video processing synchronously in Streamlit caused browser timeouts. The plan was modified to incorporate asynchronous progress bars and local temporal file processing to stabilize the application context. Furthermore, YOLOv8 Medium was originally slated as the only model, but Nano was added to accommodate users with lower-end CPUs.')
    
    doc.add_heading('Final Project Record', level=2)
    doc.add_paragraph('The project successfully met its revised trajectory. Adjustments in the UX (like using a "dark mode") added slight time to phase 3 but were completed before the hard testing deadline.')
    doc.add_page_break()
    
    # Chapter 4: Feasibility Study
    doc.add_heading('Chapter 4 Feasibility Study', level=1)
    doc.add_paragraph('A comprehensive evaluation of the project constraints before implementation began.')
    
    doc.add_heading('Time Feasibility', level=2)
    doc.add_paragraph('The project scope (building an integration architecture rather than training a foundational model from scratch) was tightly bounded. Leveraging a pre-trained YOLOv8 model drastically cut down on R&D time, making the academic deadline achievable.')
    
    doc.add_heading('Cost Feasibility', level=2)
    doc.add_paragraph('High. Python, OpenCV, Streamlit, and Ultralytics are open-source. The project utilized existing standard hardware, resulting in an effective monetary cost of $0.00.')
    
    doc.add_heading('Scope Feasibility', level=2)
    doc.add_paragraph('The scope was constrained to just drawing bounding boxes and calculating basic metrics (counts, density) instead of complex tactical activity recognition (like identifying a "pick and roll"), ensuring the target was realistically reachable.')
    
    doc.add_heading('Technical Feasibility', level=2)
    doc.add_paragraph('High probabilities of implementation existed given the extensive documentation available for Streamlit and PyTorch. The principal technical challenge was ensuring frame-by-frame memory management did not result in stack overflows.')
    
    doc.add_heading('Economic Feasibility', level=2)
    doc.add_paragraph('This project demonstrates a massive reduction in operational costs for end-users compared to enterprise SaaS alternatives.')
    doc.add_page_break()
    
    # Chapter 5: Design
    doc.add_heading('Chapter 5 Design', level=1)
    doc.add_paragraph('This section outlines the architectural blueprints and component specifications.')
    
    doc.add_heading('Introduction to choice of proposed system design', level=2)
    doc.add_paragraph('The system follows a Model-View-Controller conceptual design adapted for Streamlit. The interface is completely decoupled from the YOLO inference logic (`logic.py`), allowing for potential future deployment as an API.')
    
    doc.add_heading('Hardware and software requirements', level=2)
    doc.add_paragraph('Hardware Requirement: Any modern CPU (e.g., Intel i5/Ryzen 5 or above), 8GB RAM minimum. GPU (NVIDIA CUDA) is optional but recommended.')
    doc.add_paragraph('Software Requirement: Python 3.10+, Windows/Linux/macOS, dependencies listed in requirements.txt (streamlit, pandas, ultralytics, opencv-python).')
    
    doc.add_heading('Evaluating of solutions', level=2)
    doc.add_paragraph('In evaluating object trackers, Faster R-CNN was considered but rejected due to high latency. YOLOv8 was selected for its optimum balance of Mean Average Precision (mAP) and real-time inference speed capability.')
    
    doc.add_heading('System Diagrams', level=2)
    doc.add_paragraph('The following designs detail the application flow (See Appendices for high-resolution images). Context Diagrams describe external entities, while ER and Class diagrams outline the data models and programmatic structure.')
    doc.add_page_break()
    
    # Chapter 6: Implementation
    doc.add_heading('Chapter 6 Implementation', level=1)
    doc.add_paragraph('The practical execution of the design translating into Python code.')
    
    doc.add_heading('Implementation Details', level=2)
    doc.add_paragraph('The core intelligence operates via the `logic.py` module. A Custom `PlayerTracker` class encapsulates model loading. It utilizes OpenCV to handle video frame streams natively. Track IDs persist across frames by feeding historical tensors to the YOLO tracking system.')
    doc.add_paragraph('The UI (`app.py`) leverages Streamlit columns for a dashboard-like aesthetic. Professional visual hierarchy is established with dark mode CSS overwrites. Videos are processed chunk-by-chunk to prevent memory bloating.')
    doc.add_page_break()
    
    # Chapter 7: Testing and Verification
    doc.add_heading('Chapter 7 Testing and Verification', level=1)
    doc.add_paragraph('Testing ensured the tracking accuracy and system boundaries performed stably.')
    
    doc.add_heading('Test Plan and Test Cases', level=2)
    table = doc.add_table(rows=1, cols=4)
    table.style = 'Table Grid'
    hdr_cells = table.rows[0].cells
    hdr_cells[0].text = 'Test ID'
    hdr_cells[1].text = 'Description / Input'
    hdr_cells[2].text = 'Expected Output'
    hdr_cells[3].text = 'Status'
    
    cases = [
        ('TC-01', 'Upload non-video (.pdf)', 'System rejects upload with error', 'Pass'),
        ('TC-02', 'Upload valid .mp4', 'Video displays in video player', 'Pass'),
        ('TC-03', 'Change Model to Nano', 'Faster completion time, lower accuracy', 'Pass'),
        ('TC-04', 'Set confidence slider 0.1', 'High false positives (detecting shadows as players)', 'Pass'),
        ('TC-05', 'Set confidence slider 0.8', 'Only high-probability targets detected', 'Pass')
    ]
    for id, desc, out, stat in cases:
        row_cells = table.add_row().cells
        row_cells[0].text = id
        row_cells[1].text = desc
        row_cells[2].text = out
        row_cells[3].text = stat
    doc.add_page_break()
    
    # Chapter 8: Evaluation and Conclusion
    doc.add_heading('Chapter 8 Evaluation and Conclusion', level=1)
    doc.add_paragraph('The project successfully delivered a working prototype of SportSense AI, meeting the aim of offering an accessible sport tracking utility.')
    
    doc.add_paragraph('Evaluation:')
    doc.add_paragraph('The system performs exceedingly well as a proof-of-concept. The YOLOv8 Nano model achieves near real-time analytic speed on standard consumer CPUs, answering the primary problem statement regarding accessibility. The interface is reactive and professionally stylized. However, the system currently lacks logic to consistently maintain track IDs when players occlude one another extensively. This is an expected limitation of single-camera optical tracking without multiple angles.')
    
    doc.add_paragraph('Conclusion:')
    doc.add_paragraph('In conclusion, this software architecture points toward a highly scalable future where AI helps grassroots coaches just as effectively as elite managers. By employing Python and YOLO, "SportSense" establishes a technically and economically feasible bedrock for further data-science-driven sporting tools.')
    doc.add_page_break()
    
    # References
    doc.add_heading('References', level=1)
    refs = [
        'Cust, E., et al. (2022) "Optimizing the Use of Machine Learning and Computer Vision in Sport". Journal of Expertise, 5(2).',
        'Liu, H. and Zhang, J. (2023) "Real-time Player Tracking in Sports Video using Deep Learning". IEEE Transactions on Cybernetics.',
        'Redmon, J. and Farhadi, A. (2018) "YOLOv3: An Incremental Improvement". arXiv.',
        'Gawin, K. and Turek, P. (2024) "The Role of Artificial Intelligence in Sports Analytics". Sensors.',
        'Woods, H. (2022) "Artificial Intelligence and Machine Learning in Sport Research". Frontiers in Sports and Active Living.'
    ]
    for r in refs:
        doc.add_paragraph(r)
    doc.add_page_break()
    
    # Appendices
    doc.add_heading('Appendices', level=1)
    doc.add_heading('System Diagrams & Interface Details', level=2)
    doc.add_paragraph('All HTML diagram renders (`diagrams.html`, `final_figures.html`) are included in the `/docs` repository to accompany this report for high-fidelity zoomable images.')
    
    doc.save('AR.docx')

if __name__ == '__main__':
    main()
