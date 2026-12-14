"""Logging, console output and CSV report generation (Participant 2)."""
import csv
import logging
import os
from datetime import datetime

CSV_FIELDS = ["timestamp", "name", "url", "expected_status",
              "status_code", "response_time_ms", "status", "error"]


def setup_logging(log_file="logs/monitor.log"):
    """Log to file + console-free (console output is handled separately)."""
    os.makedirs(os.path.dirname(log_file) or ".", exist_ok=True)
    logger = logging.getLogger("api_monitor")
    logger.setLevel(logging.INFO)
    if not any(isinstance(h, logging.FileHandler) and
               h.baseFilename == os.path.abspath(log_file) for h in logger.handlers):
        handler = logging.FileHandler(log_file, encoding="utf-8")
        handler.setFormatter(logging.Formatter("%(asctime)s [%(levelname)s] %(message)s"))
        logger.addHandler(handler)
    return logger


def summarize(results):
    """Return summary statistics for a list of results."""
    total = len(results)
    counts = {"UP": 0, "SLOW": 0, "DOWN": 0, "TIMEOUT": 0, "ERROR": 0}
    for r in results:
        counts[r["status"]] = counts.get(r["status"], 0) + 1
    times = [r["response_time_ms"] for r in results if r["response_time_ms"] is not None]
    healthy = counts["UP"] + counts["SLOW"]
    return {
        "total": total,
        "counts": counts,
        "availability_pct": round(healthy / total * 100, 1) if total else 0.0,
        "avg_response_ms": round(sum(times) / len(times), 2) if times else None,
        "max_response_ms": max(times) if times else None,
    }


def save_csv(results, folder="reports"):
    """Write results to a timestamped CSV file and return its path."""
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, f"monitor_report_{datetime.now():%Y%m%d_%H%M%S}.csv")
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS)
        writer.writeheader()
        writer.writerows(results)
    logging.getLogger("api_monitor").info("CSV report saved: %s", path)
    return path


def print_console_report(results):
    """Pretty-print a monitoring table and summary to the console."""
    print(f"\n{'NAME':<22}{'STATUS':<9}{'CODE':<6}{'TIME(ms)':<11}DETAILS")
    print("-" * 75)
    for r in results:
        code = r["status_code"] if r["status_code"] is not None else "-"
        ms = r["response_time_ms"] if r["response_time_ms"] is not None else "-"
        print(f"{r['name'][:21]:<22}{r['status']:<9}{str(code):<6}{str(ms):<11}{r['error']}")
    s = summarize(results)
    print("-" * 75)
    print(f"Total: {s['total']} | Availability: {s['availability_pct']}% | "
          f"Avg: {s['avg_response_ms']} ms | Max: {s['max_response_ms']} ms")
    print("Counts:", s["counts"])
