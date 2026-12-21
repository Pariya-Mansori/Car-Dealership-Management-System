from CarManager import *


class FrontendManager:
    def __init__(self):
        self.carmanager = CarManager()

    def print_menu(self):
        print("\nprogram options: ")
        messages = [
            "1) Add a new car",
            "2) Show Available Cars",
            "3) Show Sold Cars",
            "4) Search Car",
            "5) Car Details",
            "6) Update Car",
            "7) Delete Car",
            "8) Sell Car",
            "9) Cancel Sale",
            "10) Exit",
        ]
        print('\n'.join(messages))

    def run(self):
        while True:
            self.print_menu()
            choice = input_manager.get_menu_choice()

            if choice == 1:
                self.carmanager.add_car()
            elif choice == 2:
                self.carmanager.show_available_cars()
            elif choice == 3:
                self.carmanager.show_sold_cars()
            elif choice == 4:
                self.carmanager.search_car()
            elif choice == 5:
                self.carmanager.show_car_information()
            elif choice == 6:
                self.carmanager.update_car()
            elif choice == 7:
                self.carmanager.delete_car()
            elif choice == 8:
                self.carmanager.sell_car()
            elif choice == 9:
                self.carmanager.cancel_sell_car()
            else:
                exit()
