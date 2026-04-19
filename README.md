# ⚡ SportSense AI

<div align="center">
  <h3>Next-Gen Computer Vision for Sports Analytics</h3>
  <p>A machine learning powered player tracking and analysis system built with Python, Streamlit, and YOLOv8.</p>
</div>

---

## 📖 Overview

The intersection of Artificial Intelligence (AI) and sports has ushered in a new era of performance analytics. **SportSense AI** democratizes access to elite-level sports analytics. It leverages state-of-the-art Computer Vision algorithms to automatically extract rich, granular data from video footage, removing the burden of manual tagging. 

Developed as part of a **BSc Data Science Final Project**, this system demonstrates how robust player tracking and analysis capabilities can be achieved without expensive hardware infrastructure.

## ✨ Features

- **🎥 Automated Player Tracking:** Upload `.mp4`, `.mov`, or `.avi` sports videos to automatically detect and persist player IDs across frames.
- **🧠 YOLOv8 Integration:** Uses `ultralytics` state-of-the-art YOLOv8 Nano/Medium models for high-speed, accurate detection.
- **📊 Live Statistical Engine:** Automatically calculates total frames, unique players detected, and average player density parameters.
- **💾 Data Export:** One-click download of tracking coordinates (`x`, `y`, `width`, `height`) as a structured CSV file for further data science tasks.
- **⚡ Performance Configurable:** Built-in frame skipping controls (`~3x` speedups) and confidence thresholds for custom analysis environments.
- **🎨 Premium UI/UX:** A stunning, "dark-mode" layout built purely in Streamlit with customized glassmorphism CSS components.

## 🛠️ Technology Stack

- **Language:** Python 3.10+
- **Frontend Framework:** Streamlit
- **Machine Learning / Computer Vision:** Ultralytics YOLOv8, OpenCV
- **Data Processing:** Pandas, NumPy
- **Styling:** Custom CSS with Google Fonts (`Outfit`, `Inter`)

## 🚀 Getting Started

### Prerequisites

Ensure you have Python 3.9+ installed and ideally a virtual environment.

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/SportSense-AI.git
   cd SportSense-AI
   ```

2. **Navigate to the code directory**
   ```bash
   cd code
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Application**
   ```bash
   streamlit run app.py
   ```

## 🧠 System Architecture

SportSense AI utilizes a modular processing pipeline:
1. **Input Layer:** Handles buffered video file uploads directly through the browser.
2. **Processing Layer:** Custom `PlayerTracker` class orchestrates `YOLOv8` inference, scaling video dimensions down to a 480p standard to preserve RAM while tracking persistent IDs frame-by-frame.
3. **Presentation Layer:** Displays annotated multi-codec exported frames (`H.264` / `mp4v`) and dynamic dashboard charts.

## 🎓 Academic Context

This project was developed for the **BSc Data Science Final Year Project** by **Abdhurrahman Ashfarul**. The core aim was to contrast accessible Deep Learning desktop-hybrid models against expensive enterprise solutions like *STATS SportVU* or *Hudl*.

*The repository includes system designs (UML, Sequence diagrams, ERDs) built iteratively through the final project report documentation.*

## 📄 License

This project is open-source and available for educational use. Please refer to the repository for more details.
