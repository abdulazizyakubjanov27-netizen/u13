# 1.10 normativ  # abstrakt computer
from abc import ABC, abstractmethod

class Computer(ABC):
    total_computers = 0

    def __init__(self, brand, model, year, price):
        self.brand = brand
        self.model = model
        self.year = year
        self.price = price
        Computer.total_computers += 1

    @abstractmethod
    def display_info(self):
        """Har subclass uchun ma'lumot chiqaruvchi metoda (override qilinadi)."""
        pass

    @classmethod
    def get_total_computers(cls):
        return cls.total_computers

    def __repr__(self):
        return f"{self.brand} {self.model} ({self.year}) - $ {self.price}"

class Monoblock(Computer):
    def __init__(self, brand, model, year, price, screen_size):
        super().__init__(brand, model, year, price)
        self.screen_size = screen_size
# dyuym yoki sm
    def display_info(self):
        return (f"Monoblock: {self.brand} {self.model} ({self.year}), "
                f"price=${self.price}, screen={self.screen_size}")

class Notebook(Computer):
    def __init__(self, brand, model, year, price, battery_life):
        super().__init__(brand, model, year, price)
        self.battery_life = battery_life  # soatda

    def display_info(self):
        return (f"Notebook: {self.brand} {self.model} ({self.year}), "
                f"price=${self.price}, battery={self.battery_life}h")

if __name__ == "__main__":
    m1 = Monoblock("Apple", "iMackbook 2022", 2022, 1700, "27\"")
    n1 = Notebook("Lenovo", "Thinkpad", 2021, 1000, 12)

    print(m1.display_info())
    print(n1.display_info())
    print("Jami kompyuterlar:", Computer.get_total_computers())
