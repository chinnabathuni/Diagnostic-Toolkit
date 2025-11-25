import subprocess
import re
import psutil
import datetime

def run_tcpdump(interface="eth0", duration=5):
    cmd = ["sudo", "tcpdump", "-i", interface, "-nn", "-c", "50"]
    print(f"[INFO] Capturing packets on {interface}...")
    result = subprocess.run(cmd, capture_output=True, text=True)
    return result.stdout

def parse_logs(log_file):
    errors = []
    pattern = re.compile(r"(ERROR|WARNING|CRITICAL).*")
    with open(log_file, "r") as f:
        for line in f:
            if pattern.search(line):
                errors.append(line.strip())
    return errors

def system_health():
    return {
        "cpu": psutil.cpu_percent(interval=1),
        "memory": psutil.virtual_memory().percent,
        "disk_io": psutil.disk_io_counters()._asdict(),
        "connections": len(psutil.net_connections()),
    }

def triage_summary(log_errors, health, packets):
    print("\n===== TRIAGE SUMMARY =====")
    print(f"Timestamp: {datetime.datetime.now()}\n")
    print("System Health:\n", health)
    print("\nLog Errors:")
    for e in log_errors[-10:]:
        print(" •", e)
    print("\nPacket Capture Sample:")
    print("\n".join(packets.splitlines()[:12]))
    print("==========================\n")

if __name__ == "__main__":
    packets = run_tcpdump()
    health = system_health()
    log_errors = parse_logs("/var/log/syslog")
    triage_summary(log_errors, health, packets)
