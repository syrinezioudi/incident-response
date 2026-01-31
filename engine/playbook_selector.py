def select_playbook(alert_type, severity, playbooks):
    """
    Selects an incident response playbook based on alert type and severity.
    """

    if alert_type in playbooks:
        severity_map = playbooks[alert_type]

        # Exact severity match
        if severity in severity_map:
            return severity_map[severity]

    return {
        "playbook_name": "Generic Investigation",
        "actions": [
            "Collect additional logs",
            "Escalate to SOC analyst",
            "Monitor for further activity"
        ]
    }

