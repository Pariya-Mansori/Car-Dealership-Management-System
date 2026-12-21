
class Car:
    nex_id = 1

    def __init__(self, make, model, year, odometer, price):
        self.id = Car.nex_id
        Car.nex_id += 1
        self.make = make
        self.model = model
        self.year = year
        self.odometer = odometer
        self.price = price
        self.status = "Available"
        
    def __str__(self):
        return (
        f"\n{'=' * 40}\n"
        f"          VEHICLE INFORMATION\n"
        f"{'=' * 40}\n"
        f"  Vehicle ID : {self.id}\n"
        f"  Make       : {self.make}\n"
        f"  Model      : {self.model}\n"
        f"  Year       : {self.year}\n"
        f"  Mileage    : {self.odometer:,} km\n"
        f"  Price      : ${self.price:,}\n"
        f"  Status     : {self.status}\n"
        f"{'=' * 40}"
    )
        
    def __repr__(self):
        return (f"{self.id}. make:{self.make} model:{self.model} year:{self.year} mileage:{self.odometer} price:{self.price}")
        
        
        
        
        
# car1 = Car("BMW","X5",2023,15000,50000)
# print(car1)

# car2 = Car("BMW","X7",2025,10000,60000)
# print(car2)