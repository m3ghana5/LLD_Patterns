class Computer:
    def __init__(self, cpu, ram, storage, gpu=None, liquid_cooling=False):
        self.cpu = cpu
        self.ram = ram
        self.storage = storage
        self.gpu = gpu
        self.liquid_cooling = liquid_cooling

    def __str__(self):
        return f"CPU={self.cpu}, RAM={self.ram}, Storage={self.storage}, GPU={self.gpu}, LiquidCooling={self.liquid_cooling}"

class ComputerBuilder:
    def __init__(self):
        self.cpu = None
        self.ram = None
        self.storage = None
        self.gpu = None
        self.liquid_cooling = False

    def with_cpu(self, cpu):
        self.cpu = cpu
        return self
    
    def with_ram(self, ram):
        self.ram = ram
        return self

    def with_storage(self, storage):
        self.storage = storage
        return self

    def add_gpu(self, gpu):
        self.gpu = gpu
        return self

    def enable_liquid_cooling(self):
        self.liquid_cooling = True
        return self

    def build(self):
        return Computer(self.cpu, self.ram, self.storage, self.gpu, self.liquid_cooling)

pc = (ComputerBuilder()
      .with_cpu("Intel i9")
      .with_ram("32GB")
      .with_storage("1TB SSD")
      .add_gpu("RTX 4090")
      .enable_liquid_cooling()
      .build())

print(pc)
