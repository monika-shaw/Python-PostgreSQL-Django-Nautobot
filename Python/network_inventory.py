import json 

devices = [
    {
        "name": "Router1",
        "ip": "192.168.1.1",
        "type": "Router"
    },
    {
        "name": "Switch1",
        "ip": "192.168.1.2",
        "type": "Switch"
    }
]

with open("devices.json", "w") as file:
    json.dump(devices, file, indent=4)

with open("devices.json", "r") as file:
    data = json.load(file)

for device in data:
    print(device)