# import logging
# import datetime
#
# logging.basicConfig()
# # Dekorator
# def log_decorator(level=logging.INFO):
#     def wrapper(func):
#         def inner(*args, **kwargs):
#             try:
#                 result = func(*args, **kwargs)
#
#                 if isinstance(result, str):
#                     return result
#                 else:
#                     logging.log(level, f"{func.__name__} chaqirildi.")
#                 return result
#             except Exeption as e:
#                 raise
#         return inner
#     return wrapper
#
# # ---Klasslar---
# class Computer:
#     def __init__(self, brand, model, year, price):
#         self.brand = brand
#         self.model = model
#         self.year = year
#         self.price = price
#
#     @log_decorator()
#     def display_info(self):
#         return f"INFO: {self.brand} {self.model} ({self.year}), narx: {self._price}"
#
#     @log_decorator()
#     def set_price(self, new_price):
#         if new_price < 0:
#             return "WARNING: narx manfiy bo'lishi mumkin emas"
#         self._price = new_price
#         return "INFO: narx o'zgartirildi"
#
# class Factory:
#     total_factories = 0
#
#     def __init__(self, name):
#         self.name = name
#         self.products = []
#         Factory.total_factories += 1
#
#     @log_decorator(logging.INFO)
#     def add_products(self, products):
#         if isinstance(product, Computer):
#             self.products.append(product)
#             return "INFO: mahsulot qo'shildi"
#         else:
#             return "ERROR: noto'g'ri obyekt qo'shishga urinish"
#
#     @log_decorator()
#     def list_products(self):
#         for p in self.products:
#             print(p.display_info())
#         return "INFO: ro'yxat chiqarildi"
#
#     @classmethod
#     def get_total_factories(cls):
#         return cls.total_factories
#
# pc1 = Computer("Lenovo", "ThinkPad", 2021, 900)
# pc2 = Computer("Samsung", "Galaxy", 2020, 800)
#
# print(pc1.display_info())
# print(pc2.display_info())
# print(pc2.set_price(950))
# print(pc2.set_price(-250))
#
# f1 = Factory("Toshkent zavodi")
# print(f1.add_products(pc1))
# print(f1.add_products("xato"))
# print(f1.list_products())
#
# print("Jami kompyuterlar: 2")
# print("Jami zavodlar:", Factory.get_total_factories())
#
