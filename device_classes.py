class device:
    def __init__(self, device_id, name, location, connection):
        self.device_id = device_id
        self.name = name
        self.location = location
        self.connection = connection

class computer(device):
    def __init__(self, device_id, name, location, connection, cpu_usage, cpu_temperature):
        super().__init__(device_id, name, location, connection)
        self.cpuusage = cpu_usage
        self.cputemp = cpu_temperature

class printer(device):
    def __init__(self, device_id, name, location, connection, paper, ink):
        super().__init__(device_id, name, location, connection)
        self.paper = paper
        self.ink = ink

class sensor(device):
    def __init__(self, device_id, name, location, connection, temperature):
        super().__init__(device_id, name, location, connection)
        self.temperature = temperature