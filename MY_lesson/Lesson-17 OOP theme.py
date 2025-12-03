# class Person:
#     def __init__(self, name, familie, email, password):
#         self.name = name
#         self.familie = familie
#         self.email = email
#         self.password = password
#
#     def get_info(self):
#         return f"Foydalanuvchi malumotlari: ismi {self.name}, familiyasi {self.familie}, emaili {self.email}, paroli {self.password} "
#
#
# u = Person('Abdulaziz', "Yoqubjonov", "abdulazizyakubjanov27@gmail.com", "12345678Aa")
# print(u.name, u.familie, u.email, u.password)
#
# print(dir(u))
#
# 🧩 1. Encapsulation
#
# Vazifa:
# BankAccount nomli class yarating.
#
# __balance nomli yashirin (private) o‘zgaruvchi bo‘lsin
#
# deposit() va withdraw() funksiyalari orqali balansni o‘zgartiring
#
# get_balance() orqali balansni qaytaring
#
# 💡 Qo‘shimcha: withdraw funksiyasi balansdan ortiq pulni yechishga ruxsat bermasin.
#
# 🧩 2. Inheritance
#
# Vazifa:
# Person class yarating (ism, yosh).
# Undan Student class meros olsin.
#
# Studentga qo‘shimcha grade atributini qo‘shing
#
# get_info() metodi orqali barcha ma’lumotlarni chiqaring.
#
# 🧩 3. Polymorphism
#
# Vazifa:
# Bird, Cat, Dog classlarini yarating.
# Har birida sound() funksiyasi bo‘lsin.
# Keyin for siklida har bir obyekt uchun sound() ni chaqirib chiqaring.
#
# 💡 Natija: Har biri turlicha ovoz chiqarsin.
#
# 🧩 4. Abstraction
#
# Vazifa:
# Shape nomli abstrakt class yarating.
#
# Unda area() nomli abstrakt metod bo‘lsin
#
# Rectangle va Circle classlari undan meros olsin
#
# Har biri o‘ziga mos area() ni hisoblasin.

# inheritance

class People:
    def __init__(self, name, age, jinsi, country):
        self.name = name
        self.age = age
        self.jinsi = jinsi
        self.country = country

def __init__get_info():

class Child:
    def