import subprocess
import platform

def check_connection(device):
    flag = "-n" if platform.system() == "Windows" else "-c"
    result = subprocess.run(
        ["ping", flag, "1", device.ip],
        capture_output=True,
        timeout=5
    )

    if result.returncode == 0:
        return "Online"
    else:
        return "Offline"