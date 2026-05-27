#!/usr/bin/env python3
"""
System Health Monitoring Script
Checks CPU usage, memory usage, disk usage, and running processes.
If thresholds are exceeded, alerts are printed to console and written to a log file.

Usage:
    python scripts/system_health_monitor.py
    python scripts/system_health_monitor.py --cpu 80 --memory 80 --disk 85 --processes 300
"""

import argparse
import datetime as dt
import shutil
import subprocess
from pathlib import Path

LOG_FILE = Path("system_health_alerts.log")


def run_command(command: str) -> str:
    """Run a shell command and return output safely."""
    try:
        result = subprocess.run(
            command,
            shell=True,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
        )
        return result.stdout.strip()
    except subprocess.CalledProcessError as exc:
        return f"ERROR: {exc.stderr.strip()}"


def get_cpu_usage() -> float:
    """Calculate CPU usage percentage using /proc/stat."""
    def read_cpu_times():
        with open("/proc/stat", "r", encoding="utf-8") as file:
            values = file.readline().split()[1:]
        values = list(map(int, values))
        idle = values[3] + values[4]
        total = sum(values)
        return idle, total

    idle1, total1 = read_cpu_times()
    # short delay using shell sleep to avoid importing time just for one line
    subprocess.run("sleep 1", shell=True, check=False)
    idle2, total2 = read_cpu_times()

    idle_delta = idle2 - idle1
    total_delta = total2 - total1
    if total_delta == 0:
        return 0.0
    return round((1 - idle_delta / total_delta) * 100, 2)


def get_memory_usage() -> float:
    """Calculate memory usage percentage from /proc/meminfo."""
    meminfo = {}
    with open("/proc/meminfo", "r", encoding="utf-8") as file:
        for line in file:
            key, value = line.split(":", 1)
            meminfo[key] = int(value.strip().split()[0])

    total = meminfo.get("MemTotal", 0)
    available = meminfo.get("MemAvailable", 0)
    if total == 0:
        return 0.0
    return round(((total - available) / total) * 100, 2)


def get_disk_usage(path: str = "/") -> float:
    """Calculate disk usage percentage for a path."""
    usage = shutil.disk_usage(path)
    return round((usage.used / usage.total) * 100, 2)


def get_running_process_count() -> int:
    """Count running processes using ps command."""
    output = run_command("ps -e --no-headers | wc -l")
    try:
        return int(output.strip())
    except ValueError:
        return -1


def write_alert(message: str) -> None:
    timestamp = dt.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    formatted = f"[{timestamp}] {message}"
    print(formatted)
    with LOG_FILE.open("a", encoding="utf-8") as file:
        file.write(formatted + "\n")


def main() -> None:
    parser = argparse.ArgumentParser(description="Linux System Health Monitoring Script")
    parser.add_argument("--cpu", type=float, default=80.0, help="CPU usage threshold percentage")
    parser.add_argument("--memory", type=float, default=80.0, help="Memory usage threshold percentage")
    parser.add_argument("--disk", type=float, default=85.0, help="Disk usage threshold percentage")
    parser.add_argument("--processes", type=int, default=300, help="Running process count threshold")
    parser.add_argument("--disk-path", default="/", help="Disk path to monitor")
    args = parser.parse_args()

    cpu_usage = get_cpu_usage()
    memory_usage = get_memory_usage()
    disk_usage = get_disk_usage(args.disk_path)
    process_count = get_running_process_count()

    print("===== System Health Report =====")
    print(f"CPU Usage       : {cpu_usage}%")
    print(f"Memory Usage    : {memory_usage}%")
    print(f"Disk Usage      : {disk_usage}% on {args.disk_path}")
    print(f"Running Processes: {process_count}")
    print("================================")

    alert_found = False

    if cpu_usage > args.cpu:
        alert_found = True
        write_alert(f"ALERT: CPU usage is high: {cpu_usage}% > {args.cpu}%")

    if memory_usage > args.memory:
        alert_found = True
        write_alert(f"ALERT: Memory usage is high: {memory_usage}% > {args.memory}%")

    if disk_usage > args.disk:
        alert_found = True
        write_alert(f"ALERT: Disk usage is high: {disk_usage}% > {args.disk}%")

    if process_count > args.processes:
        alert_found = True
        write_alert(f"ALERT: Running process count is high: {process_count} > {args.processes}")

    if not alert_found:
        print("System health is normal. No threshold violations found.")


if __name__ == "__main__":
    main()
