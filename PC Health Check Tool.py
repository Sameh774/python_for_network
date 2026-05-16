import psutil
import socket
import platform

def check_cpu():
    usage = psutil.cpu_percent(interval=1)
    print(f"CPU Usage     : {usage}%")

def check_ram():
    mem = psutil.virtual_memory()
    total = round(mem.total / (1024**3), 2)
    used  = round(mem.used  / (1024**3), 2)
    print(f"RAM Usage     : {used} GB / {total} GB ({mem.percent}%)")

def check_disk():
    disk = psutil.disk_usage('/')
    total = round(disk.total / (1024**3), 2)
    used  = round(disk.used  / (1024**3), 2)
    print(f"Disk Usage    : {used} GB / {total} GB ({disk.percent}%)")

def check_ip():
    hostname = socket.gethostname()
    ip = socket.gethostbyname(hostname)
    print(f"IP Address    : {ip}  (hostname: {hostname})")

def check_internet():
    try:
        socket.setdefaulttimeout(3)
        socket.socket(socket.AF_INET, socket.SOCK_STREAM).connect(("8.8.8.8", 53))
        print("Internet      : Connected")
    except OSError:
        print("Internet      : No connection")

def check_services():
    services = [p.name() for p in psutil.process_iter(['name'])]
    print(f"Running procs : {len(services)} processes active")
    print(f"Sample        : {', '.join(services[:5])}")

def check_battery():
    battery = psutil.sensors_battery()
    if battery is None:
        print("Battery       : No battery found (desktop PC)")
    else:
        percent = battery.percent
        plugged = "Plugged in" if battery.power_plugged else "On battery"
        print(f"Battery       : {percent}% — {plugged}")

def print_report():
    print("=" * 45)
    print(f"  PC Health Check — {platform.system()} {platform.release()}")
    print("=" * 45)
    check_cpu()
    check_ram()
    check_disk()
    check_ip()
    check_internet()
    check_services()
    check_battery()
    print("=" * 45)

if __name__ == "__main__":
    print_report()