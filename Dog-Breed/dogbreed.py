class Dog:
# Class variable
    species = 'mammal'
    def __init__(self, name, age):
        self.name = name
        self.age = age
mac = Dog("Pug", 10)
sun = Dog("Bulldog", 9)
print(mac.species)
print(sun.species)
print(mac.name)
print(mac.age)
print(sun.name)
print(sun.age)