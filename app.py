
import streamlit as st

from incident_manager import record_incident, get_incidents
from analyst_agent import generate_security_report
from event_analyzer import analyze_detections
from object_detector import detect_objects
from video_analyzer import extract_frames
from threat_detection import detect_threats
from drone_data import get_drone_telemetry
from drone_stream import (
    connect_drone_stream,
    read_drone_frame,
    disconnect_drone_stream
)


# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Drone Security Analyst Agent",
    page_icon="🚁",
    layout="wide"
)


# --------------------------------
# CUSTOM CSS
# --------------------------------

st.markdown("""
<style>

html {
    scroll-behavior: smooth;
}

.stApp {
    background-color: #07111F;
    color: #E6F4FF;
}

[data-testid="stSidebar"] {
    background-color: #101F33;
    border-right: 1px solid #1E3A56;
}

h1 {
    color: #00D9FF !important;
    font-weight: 700;
}

h2, h3 {
    color: #8BDFFF !important;
}

.stButton > button {
    background-color: #087EA4;
    color: white;
    border: 1px solid #00D9FF;
    border-radius: 8px;
}

.stButton > button:hover {
    background-color: #00A6CC;
    color: white;
    border-color: #00D9FF;
}

[data-testid="stMetric"] {
    background-color: #101F33;
    border: 1px solid #1E4968;
    padding: 20px;
    border-radius: 12px;
}

[data-testid="stMetricLabel"] {
    color: #8CA9C2;
}

[data-testid="stMetricValue"] {
    color: #00D9FF;
    font-size: 30px;
    font-weight: bold;
}

[data-testid="stAlert"] {
    background-color: #101F33;
    border: 1px solid #1E4968;
    border-radius: 10px;
    color: #E6F4FF;
}

[data-testid="stDataFrame"] {
    border: 1px solid #1E4968;
    border-radius: 10px;
    overflow: hidden;
}

hr {
    border-color: #1E3A56;
}

.stTextInput input {
    background-color: #101F33;
    color: #E6F4FF;
    border: 1px solid #1E4968;
    border-radius: 8px;
}

.stSelectbox div[data-baseweb="select"] > div {
    background-color: #101F33;
    border: 1px solid #1E4968;
    color: #E6F4FF;
    border-radius: 8px;
}

[data-testid="stFileUploader"] {
    background-color: #101F33;
    border: 1px dashed #00A6CC;
    border-radius: 12px;
    padding: 15px;
}

.nav-link {
    display: block;
    padding: 12px 15px;
    margin: 7px 0;
    background-color: #172B43;
    border: 1px solid #1E4968;
    border-radius: 8px;
    color: #00D9FF !important;
    text-decoration: none !important;
    font-weight: 600;
}

.nav-link:hover {
    background-color: #087EA4;
    color: white !important;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------
# MAIN HEADER
# --------------------------------

st.markdown("""
<div style="
    display: flex;
    justify-content: space-between;
    align-items: center;
    background-color: #101F33;
    padding: 20px 25px;
    border: 1px solid #1E3A56;
    border-radius: 12px;
    margin-bottom: 25px;
">
    <div>
        <h1 style="margin: 0; color: #00D9FF;">
            DRONE SECURITY ANALYST
        </h1>
        <p style="color: #8CA9C2; margin: 5px 0 0 0;">
            AI-Powered Surveillance & Threat Monitoring
        </p>
    </div>
    <div style="
    background-color: #123D36;
    color: #4DFFB5;
    padding: 9px 15px;
    border-radius: 20px;
    font-size: 13px;
">
    ● SYSTEM ONLINE
</div>
""", unsafe_allow_html=True)
    
st.caption("AI-powered drone monitoring and security analysis dashboard")


# --------------------------------
# SIDEBAR NAVIGATION
# --------------------------------

st.sidebar.markdown("""
<div style="padding: 10px 0 20px 0;">
    <h2 style="color: #00D9FF; font-size: 22px;">
        ◈ COMMAND CENTER
    </h2>
    <p style="color: #8CA9C2; font-size: 12px;">
        DRONE SURVEILLANCE SYSTEM
    </p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")
st.sidebar.markdown("### NAVIGATION")

st.sidebar.markdown("""
<a class="nav-link" href="#dashboard">⌂ Dashboard</a>
<a class="nav-link" href="#video-surveillance">▣ Video Surveillance</a>
<a class="nav-link" href="#incident-history">◷ Incident History</a>
<a class="nav-link" href="#ai-analyst">✧ AI Analyst</a>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")
st.sidebar.markdown("### SYSTEM STATUS")
st.sidebar.success("System Online")
st.sidebar.info("AI Analyst Ready")


# --------------------------------
# GET DRONE TELEMETRY
# --------------------------------

telemetry = get_drone_telemetry()


# --------------------------------
# 1. DASHBOARD / DRONE TELEMETRY
# --------------------------------

st.markdown('<div id="dashboard"></div>', unsafe_allow_html=True)

st.divider()

st.markdown("""
<div style="
    border-left: 4px solid #00D9FF;
    padding: 5px 15px;
    margin: 20px 0;
">
    <h2 style="margin: 0; color: #8BDFFF;">
        LIVE DRONE TELEMETRY
    </h2>
    <p style="color: #8CA9C2; margin: 4px 0;">
        Real-time operational monitoring
    </p>
</div>
""", unsafe_allow_html=True)

if st.button("🔄 Refresh Telemetry"):
    st.rerun()

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Altitude", f"{telemetry['altitude']} m")

with col2:
    st.metric("Speed", f"{telemetry['speed']} km/h")

with col3:
    st.metric("Battery", f"{telemetry['battery']} %")

st.subheader("📍 Drone GPS Location")

st.write(
    f"Latitude: {telemetry['latitude']} | "
    f"Longitude: {telemetry['longitude']}"
)


# --------------------------------
# SECURITY ALERTS
# --------------------------------

st.divider()
st.header("🚨 Security Alerts")

alerts = detect_threats(telemetry)

for alert in alerts:
    if alert == "No security threats detected":
        st.success(alert)
    else:
        st.warning(alert)


# --------------------------------
# 2. VIDEO SURVEILLANCE
# --------------------------------

st.markdown(
    '<div id="video-surveillance"></div>',
    unsafe_allow_html=True
)

st.divider()

st.markdown("""
<div style="
    border-left: 4px solid #00D9FF;
    padding: 5px 15px;
    margin: 25px 0 15px 0;
">
    <h2 style="margin: 0; color: #8BDFFF;">
        VIDEO SURVEILLANCE
    </h2>
    <p style="color: #8CA9C2; margin: 4px 0;">
        Live drone camera monitoring and object detection
    </p>
</div>
""", unsafe_allow_html=True)


# --------------------------------
# VIDEO SOURCE SELECTION
# --------------------------------

video_source = st.selectbox(
    "Select Video Source",
    [
        "Drone Camera Stream",
        "Upload Video"
    ]
)


# --------------------------------
# DRONE CAMERA STREAM
# --------------------------------

if video_source == "Drone Camera Stream":

    st.subheader("🚁 Connect Drone Camera")

    stream_url = st.text_input(
        "Drone Camera Stream URL",
        placeholder="Enter RTSP or supported stream URL"
    )

    if st.button("Connect Drone Camera"):

        if not stream_url.strip():

            st.warning("Please enter a drone camera stream URL.")

        else:

            with st.spinner("Connecting to drone camera..."):
                cap = connect_drone_stream(stream_url)

            if cap is None:

                st.error("Could not connect to the drone camera.")

            else:

                # Release any previous connection
                old_cap = st.session_state.get("drone_cap")

                if old_cap is not None:
                    disconnect_drone_stream(old_cap)

                st.session_state.drone_cap = cap
                st.success("Drone camera connected successfully!")

    if st.button("Capture YOLO Frame"):

        cap = st.session_state.get("drone_cap")

        if cap is None:

            st.warning("Connect a drone camera first.")

        else:

            frame, detected_objects = read_drone_frame(cap)

            if frame is not None:

                st.image(
                    frame,
                    caption="YOLO Drone Camera Detection",
                    width="stretch"
                )

                st.subheader("Detected Objects")

                if detected_objects:
                    st.dataframe(
                        detected_objects,
                        width="stretch"
                    )
                else:
                    st.info("No recognizable objects detected.")

                events = analyze_detections(detected_objects)

                st.subheader("Security Events")

                for event in events:

                    st.write(f"Event: {event['event']}")
                    st.write(f"Severity: {event['severity']}")
                    st.write(f"Details: {event['details']}")

                    if event["severity"] != "Normal":

                        record_incident(
                            event["event"],
                            event["severity"]
                        )

                        st.success("Incident recorded successfully.")

            else:

                st.warning(
                    "Unable to receive a frame from the drone stream."
                )

    if st.button("Disconnect Drone Camera"):

        cap = st.session_state.get("drone_cap")

        if cap is not None:

            disconnect_drone_stream(cap)
            st.session_state.drone_cap = None

            st.success("Drone camera disconnected.")

        else:
            st.info("No drone camera is currently connected.")


# --------------------------------
# VIDEO UPLOAD AND ANALYSIS
# --------------------------------

elif video_source == "Upload Video":

    st.subheader("🎥 Drone Video Analysis")

    uploaded_video = st.file_uploader(
        "Upload drone surveillance video",
        type=["mp4", "mov", "avi"]
    )

    if uploaded_video is not None:

        st.video(uploaded_video)

        video_key = (
            uploaded_video.name,
            uploaded_video.size
        )

        if "recorded_incidents" not in st.session_state:
            st.session_state.recorded_incidents = set()

        if st.button("🔍 Analyze Video"):

            with st.spinner("Extracting video frames..."):

                frames = extract_frames(uploaded_video)

            if not frames:

                st.error("No frames could be extracted from the video.")

            else:

                st.success(
                    f"{len(frames)} frames extracted successfully."
                )

                for index, frame in enumerate(frames):

                    st.subheader(f"Frame {index + 1}")

                    annotated_frame, detected_objects = detect_objects(frame)

                    st.image(
                        annotated_frame,
                        caption="YOLO Object Detection",
                        width="stretch"
                    )

                    st.write("Detected Objects:")

                    if detected_objects:

                        st.dataframe(
                            detected_objects,
                            width="stretch"
                        )

                    else:
                        st.info("No recognizable objects detected.")

                    events = analyze_detections(detected_objects)

                    st.write("Security Events:")

                    for event in events:

                        st.write(f"**Event:** {event['event']}")
                        st.write(f"**Severity:** {event['severity']}")
                        st.write(f"**Details:** {event['details']}")

                        incident_key = (
                            video_key,
                            index,
                            event["event"]
                        )

                        if (
                            event["severity"] != "Normal"
                            and incident_key not in st.session_state.recorded_incidents
                        ):

                            record_incident(
                                event["event"],
                                event["severity"]
                            )

                            st.session_state.recorded_incidents.add(
                                incident_key
                            )


# --------------------------------
# 3. INCIDENT HISTORY
# --------------------------------

st.markdown(
    '<div id="incident-history"></div>',
    unsafe_allow_html=True
)

st.divider()

st.markdown("""
<div style="
    border-left: 4px solid #00D9FF;
    padding: 5px 15px;
    margin: 25px 0 15px 0;
">
    <h2 style="margin: 0; color: #8BDFFF;">
        INCIDENT HISTORY
    </h2>
    <p style="color: #8CA9C2; margin: 4px 0;">
        Recorded security events and incident tracking
    </p>
</div>
""", unsafe_allow_html=True)

incident_history = get_incidents()

if incident_history:

    total_incidents = len(incident_history)

    review_required = sum(
        1 for incident in incident_history
        if incident["severity"] == "Review Required"
    )

    observation = sum(
        1 for incident in incident_history
        if incident["severity"] == "Observation"
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Total Incidents", total_incidents)

    with col2:
        st.metric("Review Required", review_required)

    with col3:
        st.metric("Observations", observation)

    st.subheader("Recorded Security Events")

    st.dataframe(
        incident_history,
        width="stretch"
    )

else:

    st.info("No incidents recorded yet.")


# --------------------------------
# 4. AI SECURITY ANALYST
# --------------------------------

st.markdown(
    '<div id="ai-analyst"></div>',
    unsafe_allow_html=True
)

st.divider()

st.markdown("""
<div style="
    border-left: 4px solid #00D9FF;
    padding: 5px 15px;
    margin: 25px 0 15px 0;
">
    <h2 style="margin: 0; color: #8BDFFF;">
        AI SECURITY ANALYST
    </h2>
    <p style="color: #8CA9C2; margin: 4px 0;">
        Intelligent incident analysis and risk assessment
    </p>
</div>
""", unsafe_allow_html=True)

incident_history = get_incidents()

if st.button("🧠 Generate AI Security Analysis"):

    with st.spinner("Gemini is analyzing drone data..."):

        report = generate_security_report(
            incident_history,
            telemetry
        )

        st.session_state.ai_report = report


# --------------------------------
# DISPLAY AI REPORT
# --------------------------------

if "ai_report" in st.session_state:

    report = st.session_state.ai_report

    if report.get("ai_status") == "Gemini AI Analysis Successful":

        st.success("🟢 Gemini AI Connected – Analysis Completed")

    elif report.get("ai_status") == "AI Analysis Failed":

        st.error("🔴 Gemini AI Analysis Failed")

    else:

        st.info("ℹ️ No incidents available for AI analysis")

    st.subheader("Security Summary")
    st.write(report["summary"])

    st.subheader("Agent Analysis")
    st.write(report["analysis"])

    st.subheader("Overall Risk Level")

    if report["risk_level"] == "High":

        st.error(report["risk_level"])

    elif report["risk_level"] == "Moderate":

        st.warning(report["risk_level"])

    else:

        st.success(report["risk_level"])

    st.subheader("Recommended Actions")

    for recommendation in report["recommendations"]:
        st.write("• " + recommendation)

else:

    st.info("Click the button above to generate an AI security report.")
