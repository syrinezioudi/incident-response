from reports.report_generator import generate_executive_report
import json
import os
from engine.incident_classifier import classify_incident
from engine.playbook_selector import select_playbook
from engine.response_executor import execute_playbook

def load_json(path):
    with open(path, "r") as f:
        return json.load(f)

def main():
    incidents = load_json("data/sample_incidents.json")
    playbooks = load_json("data/playbooks.json")
    
    final_reports = []
    
    print("\n=== SOC Incident Response & Playbook Engine ===\n")
    
    for incident in incidents:
        # Step 1: Classification
        severity = classify_incident(incident)
        incident["severity"] = severity
        
        # Step 2: Playbook selection
        playbook = select_playbook(
            incident["alert_type"],
            severity,
            playbooks
        )
        
        # Step 3: Response execution
        report = execute_playbook(incident, playbook)
        
        # IMPORTANT FIX: Preserve original incident data for dashboard display
        report["user"] = incident.get("user", "N/A")
        report["source_ip"] = incident.get("source_ip", "N/A")
        report["risk_score"] = incident.get("risk_score", "N/A")
        
        final_reports.append(report)
        
        # Console Output
        print(f"Incident ID: {report['incident_id']}")
        print(f"Alert Type: {report['alert_type']}")
        print(f"Severity: {report['severity']}")
        print(f"Playbook: {report['playbook']}")
        print("Executed Actions:")
        for action in report["executed_actions"]:
            print(f" - {action}")
        print("-" * 60)
    
    # Save reports
    os.makedirs("output", exist_ok=True)
    
    # Save incident reports
    with open("output/incident_report.json", "w") as f:
        json.dump(final_reports, f, indent=2)
    print("✅ Incident reports saved to output/incident_report.json")
    
    # Save executive reports
    executive_reports = []
    for report in final_reports:
        executive_reports.append(
            generate_executive_report(report)
        )
    
    with open("output/executive_report.json", "w") as f:
        json.dump(executive_reports, f, indent=2)
    print("✅ Executive incident reports saved to output/executive_report.json")

if __name__ == "__main__":
    main()