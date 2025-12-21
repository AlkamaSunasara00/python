class Car:
    def __init__(self,brand,modal):
        self.brand = brand
        self.modal = modal

    def full_name(self):
        return f"{self.brand} {self.modal}"
    
class ElectricCar(Car):
    def __init__(self, brand, modal,battery_size):
        super().__init__(brand, modal)
        self.battry_size = battery_size

my_tesla = ElectricCar("tesla","model S","800KWH")

print(my_tesla.full_name())
print(my_tesla.brand)
print(my_tesla.modal)
print(my_tesla.battry_size)

# my_car = Car("lamborgni","urus")
# print(my_car.brand)
# print(my_car.modal)
# print(my_car.full_name())

# my_new_car = Car("toyota","fortuner")
# print(my_new_car.brand)
# print(my_new_car.modal)
# print(my_new_car.full_name())