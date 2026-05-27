# AccuKnox Problem Statement 2 - Python Scripts

This repository contains solutions for **two objectives** from Problem Statement 2.

Chosen objectives:

1. **System Health Monitoring Script**
2. **Log File Analyzer**

## Folder Structure

```text
AccuKnox-problem-statement-2/
├── README.md
├── sample_access.log
└── scripts/
    ├── system_health_monitor.py
    └── log_file_analyzer.py
```

---

## Objective 1: System Health Monitoring Script

### Description

The script monitors Linux system health by checking:

- CPU usage
- Memory usage
- Disk usage
- Running process count

If any metric exceeds the configured threshold, an alert is printed on the console and written to `system_health_alerts.log`.

### Default Thresholds

| Metric | Default Threshold |
|---|---:|
| CPU usage | 80% |
| Memory usage | 80% |
| Disk usage | 85% |
| Running processes | 300 |

### Run Command

```bash
python3 scripts/system_health_monitor.py
```

### Run With Custom Thresholds

```bash
python3 scripts/system_health_monitor.py --cpu 75 --memory 70 --disk 80 --processes 250
```

### Sample Output

```text
===== System Health Report =====
CPU Usage       : 12.45%
Memory Usage    : 48.62%
Disk Usage      : 61.10% on /
Running Processes: 142
================================
System health is normal. No threshold violations found.
```

If a threshold is crossed:

```text
[2026-05-27 10:30:00] ALERT: CPU usage is high: 86.20% > 80.0%
```

---

## Objective 3: Log File Analyzer

### Description

The script analyzes Apache/Nginx style access logs and generates a summarized report containing:

- Total valid requests
- Number of 404 errors
- Most requested pages
- IP addresses with the most requests
- HTTP status code summary

### Run Command Using Sample Log

```bash
python3 scripts/log_file_analyzer.py --file sample_access.log
```

### Run Command Using Real Nginx Log

```bash
python3 scripts/log_file_analyzer.py --file /var/log/nginx/access.log --top 10
```

### Run Command Using Real Apache Log

```bash
python3 scripts/log_file_analyzer.py --file /var/log/apache2/access.log --top 10
```

### Output Report

The report is printed on the console and saved to:

```text
log_analysis_report.txt
```

### Sample Output

```text
===== Web Server Log Analysis Report =====
Total Valid Requests  : 10
Malformed Lines       : 0
Total 404 Errors      : 2

Top 5 Requested Pages:
  /products -> 3 requests
  /index.html -> 2 requests

Top 5 IP Addresses:
  192.168.1.10 -> 4 requests

HTTP Status Code Summary:
  200 -> 6
  201 -> 1
  403 -> 1
  404 -> 2
==========================================
```

---

## Requirements

- Python 3.8+
- Linux environment recommended for system health script
- No external Python packages required

---

## GitHub Submission Steps

```bash
git init
git add .
git commit -m "Add AccuKnox problem statement 2 scripts"
git branch -M main
git remote add origin https://github.com/<your-username>/AccuKnox-problem-statement-2.git
git push -u origin main
```

After pushing, share the GitHub repository link as the final submission.
