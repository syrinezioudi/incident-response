def generate_executive_report(incident_report):
    """
    Generates an executive-friendly incident report.
    """

    return {
        "Incident ID": incident_report["incident_id"],
        "Incident Type": incident_report["alert_type"],
        "Severity": incident_report["severity"],
        "Response Playbook": incident_report["playbook"],
        "Summary": (
            f"A {incident_report['severity']} severity "
            f"{incident_report['alert_type']} incident was detected "
            "and handled using standard SOC response procedures."
        ),
        "Actions Taken": incident_report["executed_actions"],
        "Timeline": incident_report["timeline"],
        "Status": "Contained",
        "Follow-Up Recommendations": [
            "Review access logs for related activity",
            "Confirm user credential reset",
            "Monitor for recurrence"
        ]
    }

