from storage import load_devices

print("CAMPUS DEVICE MONITOR")

devices = load_devices()

print("Total Devices:", len(devices))

for a in devices:
    a.displayinfo()

    alerts = a.alertcheck()

    if alerts:
        for alert in alerts:
            print("WARNING:", alert)
    else:
        print("All systems normal")

print("================================")
