from Validation import *


class input_manager:

    @staticmethod
    def get_valid_car_informations():
        input_fields = {
            "make": {
                "message": "Enter car make (e.g. BMW): ",
                "pattern": Validation.make_pattern
            },
            "model": {
                "message": "Enter car model (e.g. X5): ",
                "pattern": Validation.model_pattern
            },
            "year": {
                "message": "Enter manufacturing year: ",
                "pattern": Validation.year_pattern
            },
            "odometer": {
                "message": "Enter mileage in km (whole number): ",
                "pattern": Validation.odometer_pattern
            },
            "price": {
                "message": "Enter car price in USD (whole number): ",
                "pattern": Validation.price_pattern
            }
        }

        car_data = {}

        for key, value in input_fields.items():

            while True:
                user_input = input(value["message"])

                if key == "year":
                    is_valid = Validation.valid_year(user_input)
                else:
                    is_valid = Validation.valid_input(
                        value["pattern"],
                        user_input
                    )

                if is_valid:
                    car_data[key] = user_input
                    break

                print("Invalid input! Please try again.")

        car_data["year"] = int(car_data["year"])
        car_data["odometer"] = int(car_data["odometer"])
        car_data["price"] = int(car_data["price"])
        return car_data

    @staticmethod
    def get_car_deletion_information():
        car_data = {}

        deletion_fields = {
            "make": {
                "message": "Enter car make: ",
                "pattern": Validation.make_pattern
            },
            "id": {
                "message": "Enter car ID: ",
                "pattern": Validation.id_pattern
            }
        }

        for key, value in deletion_fields.items():
            while True:
                user_input = input(value["message"])

                if Validation.valid_input(value["pattern"], user_input):
                    car_data[key] = user_input
                    break

                print("Invalid input! Please try again.")

        car_data["id"] = int(car_data["id"])

        return car_data

    @staticmethod
    def get_confirmation():
        while True:
            answer = input(
                "Are you sure you want to delete this car? (yes/no) ").strip().lower()
            if answer == "yes":
                return True
            if answer == "no":
                return False

            print("Invalid input! Please try again.")

    @staticmethod
    def get_menu_choice():
        while True:
            choice = input("Enter your choice: ")
            choice_validation = Validation.valid_input(
                Validation.menu_choice_pattern, choice)
            if choice_validation:
                return int(choice)
            else:
                print("Invalid input! Please try again.")
