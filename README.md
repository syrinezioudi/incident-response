# SOC Incident Response & Playbook Engine

A Python-based **SOC Incident Response & Playbook Engine** that simulates how Security Operations Centers classify incidents, select response playbooks, execute containment actions, and generate both analyst-level and executive-ready incident reports, supported by a visual Streamlit dashboard.

---

## Project Overview

Modern SOC teams don’t just detect alerts — they **respond**, **contain**, and **document incidents**.
This project demonstrates a **SOAR-style incident response workflow**, where high-risk security incidents are automatically classified, mapped to predefined response playbooks, and processed into structured reports and dashboards.

---

## Key Capabilities

* **Incident Classification**

  * Assigns severity (LOW → CRITICAL) based on risk score and contextual factors
* **Playbook Selection**

  * Maps incident types and severity levels to predefined SOC response playbooks
* **Response Execution (Simulated)**

  * Executes containment actions safely (no real system changes)
* **Incident Timeline Generation**

  * Records a chronological timeline of detection, response, and closure
* **Executive Reporting**

  * Translates technical SOC actions into business-readable incident summaries
* **Incident Response Dashboard**

  * Visualizes severity, playbooks, actions taken, timelines, and recommendations

---

## High-Level Workflow

```
Security Incident (JSON)
        ↓
Incident Classification
        ↓
Playbook Selection
        ↓
Response Execution (Simulated)
        ↓
Incident Timeline
        ↓
Executive Report + SOC Dashboard
```

---

## Project Structure

```
soc-incident-response-playbook-engine/
│
├── main.py
│
├── data/
│   ├── sample_incidents.json
│   └── playbooks.json
│
├── engine/
│   ├── incident_classifier.py
│   ├── playbook_selector.py
│   └── response_executor.py
│
├── reports/
│   └── report_generator.py
│
├── dashboard/
│   └── ir_dashboard.py
│
├── output/
│   ├── incident_report.json
│   └── executive_report.json
│
└── README.md
```

---

## How to Run

### Install Dependencies

```bash
pip install streamlit pandas
```

### Run the Incident Response Engine

```bash
python3 main.py
```

This generates:

```
output/incident_report.json
output/executive_report.json
```

### Launch the Incident Response Dashboard

```bash
streamlit run dashboard/ir_dashboard.py
```

Access in browser:

```
http://localhost:8501
```

---

## What the Output Shows

### Analyst View

* Incident ID and type
* Assigned severity
* Selected response playbook
* Executed response actions
* Detailed incident timeline

### Executive View

* Incident summary
* Severity and status
* Actions taken
* Follow-up recommendations

---

##  Technologies & Concepts Used

* Python
* SOC Incident Response
* SOAR & Playbook Automation Concepts
* Risk-Based Severity Classification
* Incident Timeline Generation
* Executive Incident Reporting
* Streamlit Dashboards

---

##  Future Enhancements

* Automated containment integrations (SIEM / IAM simulation)
* Time-based incident correlation
* MITRE ATT&CK technique mapping
* Role-based dashboards (Tier 1 / Tier 2 / Management)
* Dockerized deployment

---

##  Author

**Twisha Sharma**
Cybersecurity | SOC Operations | Incident Response

---
