# Activity 1
# Base Class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage
    
    def call(self, number):
        print(f"{self.model} is calling {number}...")
    
    def info(self):
        print(f"Brand: {self.brand}, Model: {self.model}, Storage: {self.storage}GB")

# Inherited Class
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, storage, gpu):
        super().__init__(brand, model, storage)   # call parent constructor
        self.gpu = gpu
    
    def play_game(self, game):
        print(f"{self.model} with {self.gpu} is playing {game} 🎮")

# Creating objects
phone1 = Smartphone("Samsung", "Galaxy S23", 256)
phone2 = GamingSmartphone("Asus", "ROG Phone 7", 512, "Adreno 740")

phone1.info()
phone1.call("08123456789")

phone2.info()
phone2.play_game("Call of Duty Mobile")

# Activity 2
class Animal:
    def move(self):
        print("This animal moves in some way.")

class Dog(Animal):
    def move(self):
        print("Dog is running 🐕")

class Bird(Animal):
    def move(self):
        print("Bird is flying 🐦")

class Fish(Animal):
    def move(self):
        print("Fish is swimming 🐟")

# Polymorphism in action
animals = [Dog(), Bird(), Fish()]

for animal in animals:
    animal.move()

