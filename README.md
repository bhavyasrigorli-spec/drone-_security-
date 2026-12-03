# 🚁 Drone Security Analyst Agent

An AI-powered drone surveillance and security monitoring dashboard built using Python and Streamlit. The system analyzes drone telemetry and video footage to identify objects, detect potential security events, maintain incident records, and generate AI-powered security reports.

## 📌 Project Overview

The Drone Security Analyst Agent is designed to assist in monitoring drone operations through a centralized dashboard.

It combines simulated drone telemetry, computer vision, rule-based threat detection, incident management, and Generative AI to provide a structured view of potential security events.

## ✨ Features

- **Interactive Dashboard:** Centralized monitoring interface with a dark Command Center theme.
- **Drone Telemetry Monitoring:** Displays altitude, speed, battery level, latitude, and longitude.
- **Threat Detection:** Identifies telemetry conditions that exceed configured safety thresholds.
- **Video Surveillance:** Supports video uploads for frame extraction and analysis.
- **Object Detection:** Uses YOLOv8 to identify objects in video frames.
- **Drone Camera Stream:** Includes support for connecting to a compatible drone video stream.
- **Incident Management:** Records and maintains detected incidents using JSON storage.
- **AI Security Analyst:** Uses the Gemini API to generate security reports and recommendations based on available incident records and telemetry.
- **Section Navigation:** Provides navigation between Dashboard, Video Surveillance, Incident History, and AI Analyst.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Dashboard and user interface |
| OpenCV | Video processing and frame extraction |
| YOLOv8 | Object detection |
| Google Gemini API | AI-powered security analysis |
| Pandas | Data handling and presentation |
| JSON | Incident data storage |

## 📂 Project Structure

drone-security-agent/
│
├── app.py
├── drone_data.py
├── threat_detection.py
├── video_analyzer.py
├── object_detector.py
├── event_analyzer.py
├── incident_manager.py
├── analyst_agent.py
├── drone_stream.py
│
├── .streamlit/
│   └── config.toml
│
├── requirements.txt
├── .gitignore
├── .env
└── README.md


## ⚙️ Installation and Setup
### 1. Clone the repository
git clone YOUR_REPOSITORY_URL
cd drone-security-agent

### 2. Create a virtual environment

python -m venv venv

### 3. Activate the virtual environment

For Windows PowerShell:

.\venv\Scripts\Activate.ps1

### 4. Install dependencies

pip install -r requirements.txt

### 5. Configure the Gemini API key

Create a `.env` file in the project root directory and add:

GEMINI_API_KEY=your_gemini_api_key

Replace the placeholder with your own Gemini API key.


### 6. Run the application

streamlit run app.py

The application will open in your browser.

## 🔍 How It Works

1. Drone telemetry data is collected or simulated.
2. The threat detection module checks telemetry against configured thresholds.
3. Uploaded video footage is processed to extract frames.
4. YOLOv8 performs object detection on the extracted frames.
5. The event analyzer evaluates detections and identifies events requiring attention.
6. Incident details are stored for future reference.
7. The Gemini-powered analyst generates a report using available incident and telemetry information.

## ⚠️ Current Limitations

- Drone telemetry is simulated and does not currently come from physical drone hardware.
- Object detection identifies visible objects but does not independently establish malicious intent.
- The drone stream feature requires a compatible and reachable video stream.
- AI-generated reports depend on a valid Gemini API key and available API access.
- The Gemini analyst currently analyzes incident records and telemetry, not raw video footage.

## 🚀 Future Enhancements

- Integration with real-time drone telemetry.
- Real-time video surveillance and detection.
- Advanced anomaly detection.
- GPS-based drone tracking and geofencing.
- Automated security alerts and notifications.
- Enhanced incident analytics and reporting.

## 👩‍💻 Project

**Drone Security Analyst Agent**

Built using Python, Streamlit, Computer Vision, YOLOv8, and Generative AI.