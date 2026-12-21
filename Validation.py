from datetime import datetime
import re


class Validation:
    price_pattern = r"^[1-9]\d*$"
    year_pattern = r"^[1-9]\d*$"
    odometer_pattern = r"^(0|[1-9]\d*)$"
    menu_choice_pattern = r"^([1-9]|10)$"
    make_pattern = r"^[A-Za-z]+([ -][A-Za-z]+)?$"
    model_pattern = r"^[A-Za-z0-9]+([ -][A-Za-z0-9]+)?$"
    id_pattern = r"^[1-9]\d*$"

    @staticmethod
    def valid_input(pattern, value):  # for price|odometer|make|model|menu_choice
        if not re.fullmatch(pattern, value):
            return False
        return True

    @staticmethod
    def valid_year(year):
        current_year = datetime.now().year

        if not re.fullmatch(Validation.year_pattern, year):
            return False

        if not 1885 <= int(year) <= current_year:
            return False

        return True
    
    