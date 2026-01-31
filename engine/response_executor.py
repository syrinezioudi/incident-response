from datetime import datetime


def execute_playbook(incident, playbook):
    """
    Simulates execution of response actions and builds an incident timeline.
    """

    timeline = []
    executed_actions = []

    def log_event(event):
        timeline.append({
            "timestamp": datetime.utcnow().isoformat() + "Z",
            "event": event
        })

    # Timeline starts
    log_event("Incident detected")
    log_event(f"Incident classified as {incident['severity']}")
    log_event(f"Playbook selected: {playbook['playbook_name']}")

    # Execute actions
    for action in playbook["actions"]:
        executed_actions.append(action)
        log_event(f"Action executed: {action}")

    # Close incident
    log_event("Incident response actions completed")

    return {
        "incident_id": incident["incident_id"],
        "alert_type": incident["alert_type"],
        "severity": incident["severity"],
        "playbook": playbook["playbook_name"],
        "executed_actions": executed_actions,
        "timeline": timeline
    }

