from device_classes import device, sensor, computer, printer

print("CAMPUS DEVICE MONITOR")

pc1 = computer("pc001", "Dell1", "Lab A", True, 95, 98)
pc2 = computer("pc002", "Dell2", "Lab B", True, 50, 70)
pc3 = computer("pc003", "Dell3", "Lab B", True, 60, 60)

devices = [pc1, pc2, pc3]

for a in devices:
    print("Device ID:", a.device_id)
    print("Name:", a.name)
    print("Location:", a.location)
    print("Connection:", "Online" if a.connection else "Offline")

    alerts = a.alertcheck()

    if alerts:
        for alert in alerts:
            print("WARNING:", alert)
    else:
        print("All systems normal")

    print("================================")
