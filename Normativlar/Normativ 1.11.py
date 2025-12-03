# class ComputerProduct:
#     def __init__(self, brand, model, price):
#         self.brand = brand
#         self.model = model
#         self.price = price
#
#     @property
#     def price(self):
#         return self._price
#
#     @price.setter
#     def price(self, value):
#         if value < 0:
#             raise ValueError("Price cannot be negative")
#         self._price = value
#
#     def __repr__(self):
#         return f"{self.brand} {self.model}, price={self.price}"
#
#     # Kompyuter narxiga qarab solishtirish
#
#     def __gt__(self, other):
#         if not isinstance(other, ComputerProduct):
#             return self.price > other.price
#
#     def __eq__(self, other):
#         if not isinstance(other, ComputerProduct):
#             return NotImplemented
#         return (self.brand, self.model, self.price) == (other.brand,other.model, other.price)
#
# class Factory:
#     total_factories = 0
#
#     def __init__(self, name):
#         self.name = name
#         self.products = []
#         Factory.total_factories += 1
#
#     def add_product(self, product):
#         if not isinstance(product, ComputerProduct):
#             raise TypeError("Only ComputerProduct instances allowed")
#         self.products.append(product)
#
#     def list_products(self):
#         return list(self.products)
#
#     def __repr__(self):
#         return f"Factory({self.name}, products={len(self.products)}"
#
#     @classmethod
#     def get_total_factories(cls):
#         return cls.total_factories
#
# # ____Test___misol__ishlatish----
#
# if __name__ == "__main__":
#     f = Factory("BestComp")
#     p1 = ComputerProduct("Lenovo", "ThinkPad", 950)
#     p2 = ComputerProduct("Samsung", "Galaxy", 800)
#
#     f.add_product(p1)
#     f.add_product(p2)
#
#     print(f)
#     print("Mahsulotlar:")
#     for p in f.list_products():
#         print(" ", p)
#
#     print("p2 > p1 ?", p2 > p1)
#     # Kapsulyatsiya orqali ishlash price bilan
#
#     p1.price = 1000
#     print("p1 yangi narx:", p1.price)
#














































































