#!/usr/bin/env python3
"""
Log File Analyzer
Analyzes Apache/Nginx access logs and reports:
- Total requests
- Number of 404 errors
- Most requested pages
- IP addresses with most requests
- HTTP status code summary

Usage:
    python scripts/log_file_analyzer.py --file sample_access.log
    python scripts/log_file_analyzer.py --file /var/log/nginx/access.log --top 10
"""

import argparse
import re
from collections import Counter
from pathlib import Path

LOG_PATTERN = re.compile(
    r'(?P<ip>\S+) \S+ \S+ \[[^\]]+\] "(?P<method>\S+) (?P<path>\S+) (?P<protocol>[^\"]+)" (?P<status>\d{3}) (?P<size>\S+)'
)


def parse_log_line(line: str):
    match = LOG_PATTERN.search(line)
    if not match:
        return None
    return match.groupdict()


def analyze_log_file(file_path: Path, top_count: int) -> str:
    total_requests = 0
    malformed_lines = 0
    status_counter = Counter()
    page_counter = Counter()
    ip_counter = Counter()
    error_404_count = 0

    with file_path.open("r", encoding="utf-8", errors="ignore") as file:
        for line in file:
            parsed = parse_log_line(line)
            if not parsed:
                malformed_lines += 1
                continue

            total_requests += 1
            ip = parsed["ip"]
            path = parsed["path"]
            status = parsed["status"]

            ip_counter[ip] += 1
            page_counter[path] += 1
            status_counter[status] += 1

            if status == "404":
                error_404_count += 1

    report_lines = []
    report_lines.append("===== Web Server Log Analysis Report =====")
    report_lines.append(f"Log File              : {file_path}")
    report_lines.append(f"Total Valid Requests  : {total_requests}")
    report_lines.append(f"Malformed Lines       : {malformed_lines}")
    report_lines.append(f"Total 404 Errors      : {error_404_count}")
    report_lines.append("")

    report_lines.append(f"Top {top_count} Requested Pages:")
    for page, count in page_counter.most_common(top_count):
        report_lines.append(f"  {page} -> {count} requests")
    report_lines.append("")

    report_lines.append(f"Top {top_count} IP Addresses:")
    for ip, count in ip_counter.most_common(top_count):
        report_lines.append(f"  {ip} -> {count} requests")
    report_lines.append("")

    report_lines.append("HTTP Status Code Summary:")
    for status, count in sorted(status_counter.items()):
        report_lines.append(f"  {status} -> {count}")

    report_lines.append("==========================================")
    return "\n".join(report_lines)


def main() -> None:
    parser = argparse.ArgumentParser(description="Apache/Nginx Log File Analyzer")
    parser.add_argument("--file", required=True, help="Path to Apache/Nginx access log file")
    parser.add_argument("--top", type=int, default=5, help="Number of top records to display")
    parser.add_argument("--output", default="log_analysis_report.txt", help="Output report file path")
    args = parser.parse_args()

    file_path = Path(args.file)
    if not file_path.exists():
        raise FileNotFoundError(f"Log file not found: {file_path}")

    report = analyze_log_file(file_path, args.top)
    print(report)

    output_path = Path(args.output)
    output_path.write_text(report, encoding="utf-8")
    print(f"\nReport saved to: {output_path}")


if __name__ == "__main__":
    main()
