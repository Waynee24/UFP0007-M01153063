from device_classes import device, sensor

print("CAMPUS DEVICE MONITOR")

s1 = sensor("S001", "Temperature Sensor", "Library", True, 25)

print("Sensor INFORMATION")
print("Device ID:", s1.device_id)
print("Name:", s1.name) 
print("Location:", s1.location)
print("Connection:", s1.connection)
print("Temperature:", s1.temperature, "°C")