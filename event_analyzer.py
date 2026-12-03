
def analyze_detections(detected_objects):

    events = []

    people = 0
    vehicles = 0

    for obj in detected_objects:

        name = obj["object"]
        confidence = obj["confidence"]

        if confidence < 50:
            continue

        if name == "person":
            people += 1

        elif name in ["car", "truck", "bus", "motorcycle"]:
            vehicles += 1

    # Analyze people
    if people >= 3:
        events.append({
            "event": "Multiple people detected",
            "severity": "Review Required",
            "details": f"{people} people detected in the frame."
        })

    elif people > 0:
        events.append({
            "event": "Person detected",
            "severity": "Observation",
            "details": f"{people} person detected in the frame."
        })

    # Analyze vehicles
    if vehicles > 0:
        events.append({
            "event": "Vehicle detected",
            "severity": "Observation",
            "details": f"{vehicles} vehicle(s) detected in the frame."
        })

    if not events:
        events.append({
            "event": "No recognizable objects detected",
            "severity": "Normal",
            "details": "No supported objects were detected with sufficient confidence."
        })

    return events
