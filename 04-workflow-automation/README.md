
# Event-Driven Business Process Automation

### Automated Work Request Closure

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-333333?style=flat-square&logo=flask)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite)
![n8n](https://img.shields.io/badge/n8n-EA4B71?style=flat-square&logo=n8n&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)
![REST API](https://img.shields.io/badge/REST_API-00796B?style=flat-square)
![Status](https://img.shields.io/badge/Manual_Integration_Tests-Passed-16a34a?style=flat-square)

---

## 1. Overview

This proof of concept demonstrates an event-driven business process automation integrating a custom REST API, a persistent SQLite database and a self-hosted n8n instance running in Docker.

The objective is to automate the administrative closure of approved work requests while preserving human control over quality decisions.

The demonstration uses entirely synthetic data and independently developed code.

## 2. Business Scenario

In a fictional technical services organization, completed work must be approved by a quality reviewer before being closed.

Without automation, an additional administrative action is required after approval.

The proposed workflow automates this action while validating the current work request status and preventing duplicate event processing.

### Business Rules

- Quality approval remains a human decision.
- Only approved work requests can be automatically closed.
- Invalid events must be rejected.
- Previously processed events must not trigger duplicate business actions.
- Successful event processing must be recorded persistently.

## 3. System Architecture

```mermaid
flowchart LR
    A[Event Simulator] -->|HTTP POST| B[n8n Webhook]
    B --> C[n8n HTTP Request]
    C -->|REST API| D[Flask API]
    D <-->|Transaction| E[(SQLite)]
    D -->|JSON Response| C
    C --> F[Respond to Webhook]
    F --> A

    classDef automation fill:#fce7f3,stroke:#db2777,color:#831843
    classDef backend fill:#dbeafe,stroke:#2563eb,color:#1e3a8a
    classDef database fill:#dcfce7,stroke:#16a34a,color:#14532d

    class B,C,F automation
    class D backend
    class E database
```

### Responsibilities

| Component | Responsibility |
| :--- | :--- |
| n8n Webhook | Receive incoming events |
| HTTP Request | Forward the event to the REST API |
| Flask | Validate payloads and enforce business rules |
| SQLite | Store work requests and processed events |
| Respond to Webhook | Return the processing result |
| Docker | Host the local n8n environment |

## 4. Repository Structure

```text
04-workflow-automation/
├── mock-api/
│   └── app.py
├── n8n/
│   └── quality-approval-workflow.json
└── README.md
```

## 5. API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| GET | /health | Check API availability |
| GET | /work-requests | Retrieve synthetic work requests |
| POST | /events/quality-approved | Process an approval event |

### HTTP Response Codes

| Code | Meaning |
| :--- | :--- |
| 200 | Successful processing or duplicate event |
| 400 | Invalid event payload |
| 404 | Work request not found |
| 409 | Invalid status or conflicting event identifier |

## 6. Synthetic Dataset

The database is initialized automatically with two fictional records.

| Request ID | Title | Initial Status |
| :--- | :--- | :--- |
| WR-DEMO-001 | Inspect sample equipment | Approved |
| WR-DEMO-002 | Prepare maintenance report | In Progress |

SQLite provides persistent storage across application restarts.

## 7. Idempotency and Data Integrity

Webhook events may be delivered more than once.

The implementation prevents duplicate processing using:

- A unique event identifier
- A persistent processed-events table
- A database primary key constraint
- Transactional status updates
- Current status validation

The work request update and the processed-event record are committed within the same database transaction.

A duplicate event returns a successful HTTP response identifying it as a duplicate, without repeating the closure operation.

## 8. Local Installation

### Prerequisites

- Python 3
- Flask
- Docker Desktop
- PowerShell
- Git, if cloning the repository

The demonstration was manually tested on Windows using Docker Desktop :

### Tested Environment

| Component | Version |
| :--- | :--- |
| Python | 3.13.5 |
| Flask | 3.1.3 |
| n8n | 3.7.6 |
| Docker | 28.5.1 |
| Operating System | Windows |


### 8.1 Start the Flask API

From the repository root, open PowerShell:

```powershell
cd 04-workflow-automation/mock-api

py -m venv .venv

.\.venv\Scripts\python.exe -m pip install -r requirements.txt

.\.venv\Scripts\python.exe app.py
```

The API runs locally at:

```text
http://127.0.0.1:5000
```

Verify API availability:

```powershell
Invoke-RestMethod http://127.0.0.1:5000/health
```

Retrieve the initial dataset:

```powershell
Invoke-RestMethod http://127.0.0.1:5000/work-requests
```

Keep the Flask server running.

### 8.2 Start n8n with Docker

Open a separate PowerShell terminal.

```powershell
docker run -d --name portfolio-n8n --restart unless-stopped -p 127.0.0.1:5678:5678 -e GENERIC_TIMEZONE=America/Toronto -e TZ=America/Toronto -e N8N_ENFORCE_SETTINGS_FILE_PERMISSIONS=true -e N8N_RUNNERS_ENABLED=true -v portfolio_n8n_data:/home/node/.n8n docker.n8n.io/n8nio/n8n
```

Access n8n at:

```text
http://localhost:5678
```

Complete the local owner account setup if required.

For subsequent sessions, restart the existing container instead of creating another one:

```powershell
docker start portfolio-n8n
```

### 8.3 Import the Workflow

Import the following workflow into n8n:

[Quality Approval Workflow](n8n/quality-approval-workflow.json)

The workflow contains three nodes:

1. Webhook
2. HTTP Request
3. Respond to Webhook

The HTTP Request node uses:

```text
http://host.docker.internal:5000/events/quality-approved
```

This hostname allows the Docker Desktop container to communicate with the Flask service running on the host machine.

Other operating systems or container environments may require network configuration adjustments.

### 8.4 Verify Docker-to-Host Connectivity

```powershell
docker exec portfolio-n8n node -e "fetch('http://host.docker.internal:5000/health').then(r=>r.text()).then(console.log).catch(console.error)"
```

Expected response:

```json
{
  "status": "ok"
}
```

## 9. End-to-End Demonstration

### 9.1 Send a Quality Approval Event

Open the imported workflow in n8n and select Execute Workflow.

Once the test webhook is listening, execute the following command in PowerShell:

```powershell
$body = @{
    event_id = "EVT-N8N-001"
    event_type = "work_request.status_updated"
    data = @{
        request_id = "WR-DEMO-001"
        previous_status = "Under Review"
        new_status = "Approved"
    }
} | ConvertTo-Json -Depth 5

Invoke-RestMethod `
    -Uri "http://localhost:5678/webhook-test/quality-approval" `
    -Method POST `
    -ContentType "application/json" `
    -Body $body
```

### Observed Response

```json
{
  "event_id": "EVT-N8N-001",
  "request_id": "WR-DEMO-001",
  "result": "processed",
  "status": "Closed"
}
```

### 9.2 Verify Duplicate Event Handling

Start another test execution in n8n and resend exactly the same event.

```powershell
Invoke-RestMethod `
    -Uri "http://localhost:5678/webhook-test/quality-approval" `
    -Method POST `
    -ContentType "application/json" `
    -Body $body
```

### Observed Response

```json
{
  "event_id": "EVT-N8N-001",
  "result": "duplicate"
}
```

### 9.3 Verify Database State

```powershell
Invoke-RestMethod http://127.0.0.1:5000/work-requests
```

Expected final state:

| Request ID | Status |
| :--- | :--- |
| WR-DEMO-001 | Closed |
| WR-DEMO-002 | In Progress |

### 9.4 Repeat the Demonstration

To perform a fresh test without deleting existing data, stop Flask and start it with a new database file:

```powershell
$env:DEMO_DB_PATH = "demo-$([guid]::NewGuid()).sqlite3"

.\.venv\Scripts\python.exe app.py
```

This initializes a new synthetic dataset.

## 10. Manual Test Report

| ID | Verification | Observed Result |
| :--- | :--- | :--- |
| T-01 | API availability | PASS |
| T-02 | Work request retrieval | PASS |
| T-03 | Direct API event processing | PASS |
| T-04 | Approved-to-Closed status transition | PASS |
| T-05 | Direct API duplicate detection | PASS |
| T-06 | Docker-to-host connectivity | PASS |
| T-07 | End-to-end n8n event processing | PASS |
| T-08 | End-to-end n8n duplicate detection | PASS |

**Test date:** December 29, 2026

**Result:** 8 out of 8 recorded manual verifications passed.

These results apply only to the tested local demonstration. They do not represent production performance, load testing or an automated test suite.


### Visual Evidence

The following screenshots were captured during actual local testing on December 29, 2026.

#### Initial Operational State

![Initial database state](api-before-approval.png)

#### State After Direct API Processing

![Work request successfully closed](api-after-closure.png)

#### Successful n8n Integration

![Successful n8n execution](n8n-successful-execution.webp)

These screenshots demonstrate actual execution using synthetic data in a local environment.


## 11. Business Value

The demonstration illustrates how event-driven automation can support:

- Reduced repetitive administrative activities
- Consistent execution of business rules
- Improved operational traceability
- Reliable integration between systems
- Prevention of duplicate business actions
- Separation of human decisions and automated processing

These are potential business benefits. No actual client cost savings or productivity improvements are claimed.

## 12. Current Limitations and Future Improvements

The current implementation is a local proof of concept.

Planned improvements include:

- Automated unit and integration tests
- Explicit dependency version pinning
- Docker Compose configuration
- Webhook authentication
- API authorization
- Structured error monitoring
- Controlled retry mechanisms
- HTTP error response propagation through n8n
- Integration with analytical dashboards
- Continuous integration

The current workflow does not connect to a real ClickUp workspace or any client infrastructure.

The exported workflow has been reviewed for sensitive content, but importing the cleaned export into a separate instance has not yet been verified.

## 13. Confidentiality and Security

All work requests, event identifiers and business scenarios are fictional.

No client data, proprietary source code, production credentials or confidential business rules are included.

The services are intended for local demonstration only and must not be exposed publicly without additional security controls.

Generated SQLite databases, virtual environments and credentials should not be committed to version control.

## 14. Related Documentation

- [Business Requirements Document](../01-business-analysis/business-requirements.md)
- [Business Process Analysis](../02-process-modeling/process-analysis.md)
- [System Architecture](../03-system-architecture/system-architecture.md)
- [Python REST API](mock-api/app.py)
- [n8n Workflow](n8n/quality-approval-workflow.json)

---

**Author:** Mehdi Bouzouita

IT Consulting | Business Analysis | Process Automation | Systems Integration

[GitHub Profile](https://github.com/mehdi-bouzouita)
