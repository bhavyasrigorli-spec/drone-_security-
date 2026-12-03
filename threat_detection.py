
def detect_threats(telemetry):

    alerts = []

    if telemetry["altitude"] > 130:
        alerts.append("High altitude detected")

    if telemetry["speed"] > 50:
        alerts.append("Unusual drone speed detected")

    if telemetry["battery"] < 70:
        alerts.append("Low battery warning")

    if len(alerts) == 0:
        alerts.append("No security threats detected")

    return alerts
