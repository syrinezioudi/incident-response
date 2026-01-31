def classify_incident(incident):
    """
    Classifies an incident based on risk score and context.
    """

    risk = incident.get("risk_score", 0)
    user = incident.get("user", "")
    source_ip = incident.get("source_ip", "")

    # Base severity from risk score
    if risk >= 80:
        severity = "CRITICAL"
    elif risk >= 60:
        severity = "HIGH"
    elif risk >= 40:
        severity = "MEDIUM"
    else:
        severity = "LOW"

    # Context-based escalation
    if user == "admin" and severity != "CRITICAL":
        severity = "HIGH"

    if not source_ip.startswith("10.") and severity == "MEDIUM":
        severity = "HIGH"

    return severity

