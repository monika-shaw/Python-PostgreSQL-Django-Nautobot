from device import NetworkDevice
from monitor import check_connection

devices = [
    NetworkDevice("Google", "8.8.8.8"),
    NetworkDevice("Cloudflare", "1.1.1.1")
]

for device in devices:
    status = check_connection(device)

    print("Name :", device.name)
    print("IP :", device.ip)
    print("Status :", status)