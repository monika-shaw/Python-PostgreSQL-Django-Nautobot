devices = []

def add_device(name, ip, device_type):
    device ={
        "name":name,
        "ip":ip,
        "type":device_type
    }

    devices.append(device)
    print("Device added!")


def show_devices():
    for device in devices:
        print(device)

add_device("Router 1", "192.168.1.1", "Router")

show_devices()
