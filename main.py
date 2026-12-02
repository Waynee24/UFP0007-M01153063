from device_classes import device, computer

print("CAMPUS DEVICE MONITOR")

pc1 = computer("PC001", "Dell OptiPlex", "Lab A", True, 40, 65)

print("Device ID:", pc1.device_id)
print("Name:", pc1.name)
print("Location:", pc1.location)
print("Connection:", pc1.connection)
print("CPU Usage:", pc1.cpuusage, "%")
print("CPU Temperature:", pc1.cputemp, "°C")