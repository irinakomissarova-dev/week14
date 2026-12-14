class Animal:
    def __init__(self, pet_name):
        self.name = pet_name
        self.ears = 2
        self.legs = 4
        self.tail = 1

    def sees(self, other):
        print(f"{self.name} sees {other.name}.")


class Dog(Animal):
    def __init__(self, dog_name):
        super().__init__(dog_name)

    def bark(self):
        print(f"{self.name}: Woof!")

    def sniff_bone(self):
        print(f"{self.name} is sniffing a bone.")

    def dog_sees(self, other):
        super().sees(other)
        if isinstance(other, Cat):
            self.bark()


class Cat(Animal):
    def __init__(self, cat_name):
        super().__init__(cat_name)

    def meow(self):
        print(f"{self.name}: Meow!")

    def groom(self):
        print(f"{self.name} is grooming itself.")

    def hiss(self):
        print(f"{self.name}: Hissss!")

    def cat_sees(self, other):
        super().sees(other)
        if isinstance(other, Dog):
            self.hiss()


my_cat = Cat("Milo")
my_dog = Dog("Buddy")
my_cat.meow()
my_dog.bark()
my_cat.groom()
my_dog.sniff_bone()
my_dog.dog_sees(my_cat)
my_cat.cat_sees(my_dog)
