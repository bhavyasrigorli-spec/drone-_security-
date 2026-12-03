
import json
import os
from datetime import datetime

FILE_NAME = "incidents.json"


def load_incidents():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)

    return []


incidents = load_incidents()


def record_incident(event, severity):

    incident = {
        "event": event,
        "severity": severity,
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    incidents.append(incident)

    with open(FILE_NAME, "w") as file:
        json.dump(incidents, file, indent=4)

    return incident


def get_incidents():
    return incidents
