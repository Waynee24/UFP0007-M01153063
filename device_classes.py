class device:
    def __init__(self, device_id, name, location, connection):
        self.device_id = device_id
        self.name = name
        self.location = location
        self.connection = connection

    def alertcheck(self):
        alerts = []

        if not self.connection:
            alerts.append("Device is offline")

        return alerts    
   
class computer(device):
    def __init__(self, device_id, name, location, connection, cpu_usage, cpu_temperature):
        super().__init__(device_id, name, location, connection)
        self.cpuusage = cpu_usage
        self.cputemp = cpu_temperature

    def alertcheck(self):
        alerts = super().alertcheck()

        if self.connection:
            if self.cpuusage >= 90:
                alerts.append("High CPU Usage")

            if self.cputemp >=90:
                alerts.append("High CPU Temperature")

        return alerts

class printer(device):
    def __init__(self, device_id, name, location, connection, paper, ink):
        super().__init__(device_id, name, location, connection)
        self.paper = paper
        self.ink = ink

    def alertcheck(self):
        alerts = super().alertcheck()

        if self.connection:
            if self.paper <= 10:
                alerts.append("Low Paper")

            if self.ink <=25:
                alerts.append("Low Ink")

        return alerts        

class sensor(device):
    def __init__(self, device_id, name, location, connection, temperature):
        super().__init__(device_id, name, location, connection)
        self.temperature = temperature

    def alertcheck(self):
        alerts = super().alertcheck()

        if self.connection:
            if self.temperature >= 40:
                alerts.append("High Temperature")

            return alerts    