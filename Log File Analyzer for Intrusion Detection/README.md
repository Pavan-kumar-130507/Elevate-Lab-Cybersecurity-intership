# Sentinel SOC – Log File Analyzer for Intrusion Detection

A Python-based SOC dashboard for analyzing Apache and SSH logs and identifying suspicious activity.

## Features
- Apache access log analysis
- SSH authentication log analysis
- SSH brute-force detection
- Suspicious URL scanning detection
- Traffic spike detection
- FireHOL Level 1 IP reputation checking
- Security alerts and severity filtering
- IP, HTTP status and hourly traffic charts
- PDF security report generation
- Responsive web dashboard

## Technology Stack
- Python and Flask
- Pandas and Matplotlib
- ReportLab
- HTML, CSS and JavaScript

## Installation

Clone the repository and enter the project folder:



Install dependencies:



Run the application:



Open  in your browser. In Codespaces, use forwarded port 5000.

## Threat Intelligence
Uses the public FireHOL Level 1 feed: https://github.com/firehol/blocklist-ipsets. The feed is cached locally and can use the cache when offline.

## Limitations
This is an educational, rule-based log analysis project. It analyzes configured log files rather than continuously monitoring network traffic. Alerts are indicators for investigation, not proof of an attack.

## Future Enhancements
- Live log ingestion
- Advanced event correlation
- Configurable detection thresholds
- Machine-learning-assisted anomaly detection

## Author
Developed as a cybersecurity learning project.

**Sentinel SOC – Turning Log Data into Security Insights.**
