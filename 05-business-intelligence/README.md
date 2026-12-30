
# Operational Performance Dashboard

### Business Intelligence & Operational Analytics

![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat-square&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Data](https://img.shields.io/badge/Data-Synthetic-64748B?style=flat-square)

---

## 1. Overview

This interactive business intelligence dashboard demonstrates how operational data can be transformed into actionable business insights.

It supports performance monitoring, workload analysis, quality measurement and operational decision-making within a fictional technical services organization.

The dashboard contains 360 synthetic work requests covering January to June 2026.

## 2. Business Objectives

- Monitor operational performance
- Identify workload imbalances
- Track delivery deadlines
- Evaluate service quality
- Monitor outstanding work requests
- Support data-driven management decisions

## 3. Dashboard Preview

![Operational Performance Dashboard](dashboard-screenshot.webp)

## 4. Interactive Features

- Dynamic KPI calculations
- Filtering by creation month
- Filtering by technician
- Filtering by service type
- Filtering by work request status
- Monthly work request volume analysis
- Work request status distribution
- Active workload analysis by technician
- Paginated work request register
- Filtered CSV export
- Responsive interface
- KPI methodology documentation

## 5. Key Performance Indicators

| KPI | Definition |
| :--- | :--- |
| Total Work Requests | Number of requests in the filtered dataset |
| Throughput | Number of closed requests in the selected creation cohort |
| Active Backlog | Number of requests not yet closed |
| On-Time Completion | Requests closed by their deadline divided by closed requests |
| First-Pass Quality | Requests approved on first review divided by requests with known review outcomes |
| Average Cycle Time | Average elapsed time between work start and closure for closed requests |

All indicators are recalculated when filters are applied.

Throughput is measured by creation cohort in this demonstration, rather than by closure month.

## 6. Synthetic Dataset

The dataset represents a fictional operational snapshot as of June 30, 2026.

| Dimension | Value |
| :--- | :--- |
| Work requests | 360 |
| Technicians | 6 |
| Reporting period | January–June 2026 |
| Data classification | Synthetic |
| Time zone | UTC |

### Data Model

| Field | Description |
| :--- | :--- |
| id | Unique work request identifier |
| technician | Assigned fictional technician |
| type | Service category |
| status | Current lifecycle status |
| created | Creation timestamp |
| started | Work start timestamp |
| due | Delivery deadline |
| closed | Closure timestamp |
| first_pass | First-pass quality outcome |

## 7. Observed Dashboard Results

The following results were calculated using the complete synthetic dataset.

| Indicator | Result |
| :--- | ---: |
| Total work requests | 360 |
| Closed work requests | 316 |
| Active backlog | 44 |
| On-time completion | 66.5% |
| First-pass quality | 81.2% |
| Average cycle time | 57.4 hours |

These figures are calculated from synthetic data and do not represent actual client performance.

## 8. Illustrative Business Insights

The synthetic dataset illustrates several potential areas for operational improvement:

- Delivery performance monitoring
- Workload balancing across technicians
- Identification of quality improvement opportunities
- Backlog prioritization
- Analysis of work request volumes

A business analyst could use these observations to formulate hypotheses, investigate root causes and propose improvement initiatives.

## 9. Technical Architecture

```mermaid
flowchart LR
    A[Synthetic Dataset] --> B[JavaScript Filtering]
    C[User Filters] --> B
    B --> D[KPI Calculations]
    B --> E[Data Visualization]
    B --> F[Work Request Register]
    B --> G[CSV Export]
```

The dashboard uses native HTML, CSS and JavaScript.

The dataset is embedded directly in the HTML file, allowing the dashboard to run without a backend server or external dependencies.

## 10. Running the Dashboard

Download the following file:

[Interactive Dashboard](index.html)

Open it in a modern web browser such as Chrome, Edge or Firefox.

No additional software installation or configuration is required.

## 11. Validation

The dashboard was tested for:

- KPI calculations
- Combined filters
- Filter reset
- Table pagination
- CSV export
- Empty result handling
- Responsive layout

The dashboard was also opened successfully in the local Windows environment.

## 12. Current Limitations and Future Improvements

- Static synthetic dataset
- No live connection to the Flask REST API
- No user authentication
- No historical snapshot reconstruction
- No scheduled data refresh

Future improvements may include SQL-based analytical queries, API integration and automated reporting.

## 13. Confidentiality

All records, technician names, operational metrics and business scenarios are fictional.

No client information or proprietary business data is included.

## 14. Related Documentation

- [Business Requirements](../01-business-analysis/business-requirements.md)
- [Process Modeling](../02-process-modeling/process-analysis.md)
- [System Architecture](../03-system-architecture/system-architecture.md)
- [Workflow Automation](../04-workflow-automation/README.md)

---

**Author: Mehdi Bouzouita**

Business Intelligence | Data Analytics | Business Analysis
