
<h1 align="center">Business Transformation Case Study</h1>

<h3 align="center">
From Spreadsheet-Based Operations to an Integrated Digital Ecosystem
</h3>

<p align="center">
Business Analysis • IT Consulting • Project Management • Process Automation • Business Intelligence
</p>

<p align="center">
<img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white">
<img src="https://img.shields.io/badge/Flask-333333?style=flat-square&logo=flask">
<img src="https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite">
<img src="https://img.shields.io/badge/n8n-EA4B71?style=flat-square&logo=n8n&logoColor=white">
<img src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white">
<img src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black">
</p>

---

## Executive Summary

This professional portfolio case study explores the digital transformation of a fictional technical services organization transitioning from spreadsheet-based operations to a centralized, automated and data-driven management environment.

Informed by my 18 months of independent IT consulting experience, this project demonstrates the relationship between business requirements, process optimization, technology implementation and operational performance.

It combines business analysis deliverables, technical architecture, a working automation proof of concept, an interactive business intelligence dashboard and a proposed project delivery strategy.

All scenarios and datasets are fictional. No confidential client information or proprietary implementations are reproduced.

## Project at a Glance

| Dimension | Portfolio Deliverable |
| :--- | :--- |
| Business Analysis | Business requirements, stakeholder analysis and user stories |
| Process Modeling | AS-IS and TO-BE process models |
| Architecture | System integration design and conceptual data model |
| Automation | Working Flask, SQLite and n8n proof of concept |
| Business Intelligence | Interactive dashboard with six dynamic KPIs |
| Project Management | Delivery roadmap, product backlog, RACI and risk register |

### Demonstration Highlights

- 6 complementary project domains
- 8 successful recorded manual integration checks
- 360 synthetic operational records
- 6 dynamically calculated business KPIs
- 3 connected n8n workflow nodes
- Persistent duplicate event detection

These figures describe the portfolio demonstration, not actual client performance.

## Business Challenge

The fictional organization faces common operational challenges:

- Fragmented spreadsheet-based information
- Manual work assignment and progress tracking
- Repetitive administrative tasks
- Limited operational visibility
- Inconsistent quality monitoring
- Time-consuming management reporting

The proposed transformation addresses these challenges through centralized information, standardized processes, event-driven automation and operational analytics.

## Transformation Approach

```mermaid
flowchart TD
    A[Business Requirements] --> B[Process Analysis]
    B --> C[Solution Architecture]
    C --> D[Technical Implementation]
    D --> E[Workflow Automation]
    D --> F[Business Intelligence]
    E --> G[Testing and Validation]
    F --> G
    G --> H[Proposed Deployment and Handover]
```

## Repository Navigation

| Section | Deliverable |
| :--- | :--- |
| 01 — Business Analysis | [Business Requirements Document](01-business-analysis/business-requirements.md) |
| 02 — Process Modeling | [AS-IS and TO-BE Process Analysis](02-process-modeling/process-analysis.md) |
| 03 — System Architecture | [Architecture and Integration Design](03-system-architecture/system-architecture.md) |
| 04 — Workflow Automation | [Technical Implementation and Test Results](04-workflow-automation/README.md) |
| 05 — Business Intelligence | [Interactive Dashboard and KPI Methodology](05-business-intelligence/README.md) |
| 06 — Project Management | [Project Delivery and Product Management Plan](06-project-management/project-delivery-plan.md) |

---

## Technical Demonstration 1 — Workflow Automation

### Automated Work Request Closure

An event-driven automation proof of concept integrating a custom Flask REST API, a persistent SQLite database and n8n running in Docker.

The demonstration automatically closes an approved work request while validating its current status and preventing duplicate event processing.

```mermaid
flowchart LR
    A[Webhook Event] --> B[n8n]
    B --> C[Flask REST API]
    C <--> D[(SQLite)]
    C --> E[Processing Result]
    E --> B
```

### Successful Execution

![Successful n8n execution](04-workflow-automation/n8n-successful-execution.webp)

### Demonstrated Capabilities

- REST API development
- Webhook-based integration
- Transactional database updates
- Business rule validation
- Persistent idempotency
- Docker-based self-hosting
- End-to-end integration testing

### Recorded Test Results

| Verification | Result |
| :--- | :--- |
| API availability | PASS |
| Database retrieval | PASS |
| Direct API event processing | PASS |
| Status transition | PASS |
| Direct API duplicate detection | PASS |
| Docker-to-host connectivity | PASS |
| End-to-end n8n processing | PASS |
| End-to-end duplicate detection | PASS |

All eight recorded manual checks passed in the local test environment.

[View implementation, installation instructions and test evidence](04-workflow-automation/README.md)

---

## Technical Demonstration 2 — Business Intelligence

### Operational Performance Dashboard

An interactive dashboard designed to support operational monitoring and data-driven decision-making.

![Operational Performance Dashboard](05-business-intelligence/dashboard-screenshot.webp)

### Interactive Capabilities

- Six dynamic business KPIs
- Combined filters by month, technician, service type and status
- Monthly operational volume analysis
- Work request status distribution
- Active workload analysis
- Paginated work request register
- Filtered CSV export

### Synthetic Dataset Results

| KPI | Result |
| :--- | ---: |
| Total work requests | 360 |
| Closed work requests | 316 |
| Active backlog | 44 |
| On-time completion | 66.5% |
| First-pass quality | 81.2% |
| Average cycle time | 57.4 hours |

These metrics are calculated from synthetic records and do not represent client performance.

The dashboard runs directly in a modern web browser without external dependencies.

[View dashboard documentation](05-business-intelligence/README.md)

[Download dashboard source](05-business-intelligence/index.html)

---

## Project Management & Product Ownership

The proposed project delivery strategy covers the complete organizational transformation lifecycle.

- Product vision and value proposition
- MoSCoW backlog prioritization
- Illustrative 12-week delivery roadmap
- Stakeholder management and RACI matrix
- Risk identification and mitigation
- Change request management
- Quality assurance and acceptance criteria
- Deployment and user adoption strategy
- Maintenance and knowledge transfer

[View the project delivery plan](06-project-management/project-delivery-plan.md)

## Technology Stack

| Category | Technologies and Methods |
| :--- | :--- |
| Business Analysis | Requirements analysis, user stories, MoSCoW |
| Process Modeling | AS-IS, TO-BE, Mermaid, UML |
| Project Management | Agile principles, roadmap, RACI |
| Backend Development | Python, Flask |
| Database | SQLite, SQL |
| Automation | n8n, REST APIs, Webhooks |
| Infrastructure | Docker |
| Business Intelligence | HTML, CSS, JavaScript, KPI analysis |
| Documentation | Markdown |
| Version Control | Git, GitHub |

## Implementation Status

| Deliverable | Status |
| :--- | :--- |
| Business requirements | Documented |
| Business process models | Documented |
| System architecture | Proposed and documented |
| Flask REST API | Implemented and manually tested |
| SQLite persistence | Implemented |
| n8n workflow | Implemented and manually tested |
| Duplicate event detection | Manually validated |
| Interactive BI dashboard | Implemented |
| Project delivery plan | Proposed and documented |
| Enterprise production deployment | Not performed |

## Limitations & Future Improvements

This repository demonstrates selected capabilities of a proposed enterprise solution through independent proofs of concept.

Potential future improvements include:

- Automated integration tests and continuous integration
- Docker Compose deployment
- Webhook authentication and API authorization
- Structured monitoring and retry mechanisms
- Live API-to-dashboard integration
- Reproducible synthetic data generation script
- AI-assisted operational reporting
- Additional platform integration demonstrations

The current BI dashboard uses an embedded synthetic dataset and is not connected to the Flask API.

The automation demonstration does not connect to a production ClickUp workspace.

## Development Approach

This portfolio was developed through an AI-assisted workflow, combining iterative design, implementation, local execution, manual validation and technical documentation.

The business scenario reflects general concepts drawn from my professional consulting experience, while the technical demonstrations are independent portfolio implementations.

## Confidentiality & Intellectual Property

This repository is an independent professional portfolio project.

It does not contain:

- Confidential client information
- Proprietary client source code
- Production credentials
- Internal business rules
- Actual client operational datasets

All business scenarios, technical demonstrations and datasets are fictional or independently recreated.

No production deployment, organizational acceptance or measured client productivity gains are claimed.

## About the Author

**Mehdi Bouzouita**

Computer Science and Software Engineering background at UQAM, combined with 18 months of independent IT consulting experience.

Professional interests:

- IT Project Management & Product Ownership
- IT Consulting & Business Analysis
- Data & Business Intelligence
- AI & Process Automation

Montréal, QC, Canada

[Professional GitHub Profile](https://github.com/mehdi-bouzouita)

---

<p align="center">
<i>Understanding business. Designing solutions. Delivering value.</i>
</p>
