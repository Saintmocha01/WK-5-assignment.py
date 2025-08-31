class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage  # in GB
        self.battery = battery  # in mAh

    def show_specs(self):
        print(f"{self.brand} {self.model}: {self.storage}GB, {self.battery}mAh battery")

    def make_call(self, number):
        print(f"Calling {number}...")  # Removed emoji

class SmartphonePro(Smartphone):
    def __init__(self, brand, model, storage, battery, camera_megapixels):
        super().__init__(brand, model, storage, battery)
        self.camera_megapixels = camera_megapixels

    def show_specs(self):
        print(f"{self.brand} {self.model} PRO: {self.storage}GB, {self.battery}mAh, {self.camera_megapixels}MP Camera")

    def take_photo(self):
        print(f"Taking a photo with {self.camera_megapixels}MP camera!")  # Removed emoji

# Test Smartphones
phone1 = Smartphone("Samsung", "Galaxy A12", 64, 5000)
phone2 = SmartphonePro("Apple", "iPhone 14 Pro", 256, 4352, 48)

phone1.show_specs()
phone1.make_call("0712345678")
print()
phone2.show_specs()
phone2.take_photo()
phone2.make_call("0798765432")
