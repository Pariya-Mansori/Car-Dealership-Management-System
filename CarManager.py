from Car import *
from Validation import *
from Get_Input import *


class CarManager:
    def __init__(self):
        self.cars = []

    def add_car(self):
        print("\n========== ADD NEW CAR ==========")

        car_data = input_manager.get_valid_car_informations()
        car = Car(**car_data)
        self.cars.append(car)

        print("\nCar added successfully!")
        print(car)

    def delete_car(self):
        car_data = input_manager.get_car_deletion_information()

        for car in self.cars:
            if car.make == car_data["make"] and car.id == car_data["id"]:
                confirmation = input_manager.get_confirmation()
                if confirmation:
                    self.cars.remove(car)
                    print("Car deleted successfully!")
                else:
                    print("Car deletion cancelled.")
            return

        print("Car doesn't exist.")

    def update_car(self):
        pass

    def show_car_information(self):
        while True:
            car_id = input("enter id: ")
            id_validation = Validation.valid_input(
                Validation.id_pattern, car_id)
            if id_validation:
                for car in self.cars:
                    if int(car_id) == car.id:
                        print(car)
                        break
                else:
                    print("No car found with this ID!")
                    continue

                break
            else:
                print("Invalid ID! Please try again.")

    def show_available_cars(self):
        for car in self.cars:
            if car.status == "Available":
                print(f"\nAvailable cars:\n{repr(car)}")
                break
        else:
            print("There are no cars available.")

    def show_sold_cars(self):
        for car in self.cars:
            if car.status == "Sold":
                print(f"\nsold cars:\n{repr(car)}")
                break
        else:
            print("No cars have been sold!")

    def sell_car(self):
        while True:
            car_id = input("enter id: ")
            id_validation = Validation.valid_input(
                Validation.id_pattern, car_id)
            if id_validation:
                for car in self.cars:
                    if int(car_id) == car.id:
                        car.status = "Sold"
                        print("Car sold successfully!")
                        break
                else:
                    print("No car found with this ID!")
                    continue

                break
            else:
                print("Invalid ID! Please try again.")

    def cancel_sell_car(self):
        while True:
            car_id = input("enter id: ")
            id_validation = Validation.valid_input(
                Validation.id_pattern, car_id)
            if id_validation:
                for car in self.cars:
                    if int(car_id) == car.id:
                        if car.status == "Sold":
                            car.status = "Available"
                            print("Car sale has been successfully canceled!")
                            break
                        else:
                            print("No active sale found for this car!")
                        break
                else:
                    print("No car found with this ID!")
                    continue

                break
            else:
                print("Invalid ID! Please try again.")

    def search_car(self):   # by ID & make & model
        pass
