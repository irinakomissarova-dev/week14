class Animal:
    def __init__(self, pet_name):
        self.name = pet_name
        self.ears = 2
        self.legs = 4
        self.tail = 1

class Cat(Animal):
    def __init__(self, pet_name):
        super().__init__(pet_name)

    def meow(self):
        print(f"{self.name}: Meow!")

    def groom(self):
        print(f"{self.name} is grooming itself.")

    def hiss(self):
        print(f"{self.name}: Hssssssss!")

    def cat_sees(self, other):
        if isinstance(other, Dog):
            self.hiss()


class Dog(Animal):
    def __init__(self, pet_name):
        super().__init__(pet_name)

    def bark(self):
        print(f"{self.name}: Woof-Woof!")

    def sniff_bone(self):
        print(f"{self.name} is sniffing a bone.")

    def dog_sees(self, other):
        if isinstance(other, Cat):
            self.bark()


my_cat = Cat("Snowball")
my_dog = Dog("Rex")

my_cat.meow()
my_dog.dog_sees(my_cat)
my_cat.cat_sees(my_dog)
