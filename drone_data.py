
import random

def get_drone_telemetry():

    telemetry = {
        "altitude": random.randint(80, 150),
        "speed": random.randint(20, 60),
        "battery": random.randint(60, 100),
        "latitude": round(17.6868 + random.uniform(-0.01, 0.01), 6),
        "longitude": round(83.2185 + random.uniform(-0.01, 0.01), 6),
    }

    return telemetry
