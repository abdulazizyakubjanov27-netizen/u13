# a = 12
# print(type(a))

# Animal classini yozamiz
# nomi,yoshi,rang

# class Animals:
#     def __init__(self,turi,yoshi):
#         self.turi=turi
#         self.yoshi=yoshi
#
#
#     def get_info(self):
#         return f'Turi:{self.turi} yoshi:{self.yoshi}'

# u1=Animals('yolbars',10)
# print(u1.turi)
# print(u1.yoshi)
# print(u1.get_info())

# print(dir(u1))
# a = 'salom'
# print(dir(a))

# inheritance

# class People:
#     def __init__(self, name, age, jinsi, country):
#         self.name = name
#         self.age = age
#         self.jinsi = jinsi
#         self.country = country
#
#     def get_info(self):
#         return f'{self.name} {self.age} {self.jinsi}'
#
#
# class Student(People):
#     def __init__(self, name, age, jinsi, country, course, fak):
#         super().__init__(name, age, jinsi, country)
#         self.course = course
#         self.fak = fak
#
#
# class Employee(People):
#     def __init__(self, name, age, jinsi, country, salary, departament):
#         super().__init__(name, age, jinsi, country)
#         self.salary = salary
#         self.departament = departament
#
#
# s1 = Student('Ali', 13, 'M', 'uz', 2, 'DIF')
# e1 = Employee('Vali', 33, 'M', 'uz', 3000, 'TEX')
#
# print(s1.name)
# print(s1.get_info())
# print(e1.get_info())
#
# class Phone:
#     def __init__(self, name, model, color, os):
#         self.name = name
#         self.model = model
#         self.color = color
#         self.os = os
#
#     def get_info(self):
#         return self.name
#
#
# class Android(Phone):
#     def __init__(self, name, model, color, os, pen):
#         super().__init__(name, model, color, os)
#         self.pen = pen
#
#     def get_info(self):
#         return self.pen
#
# class RedMi(Android):
#     def __init__(self, name, model, color, os, pen, battery_life):
#         super().__init__(name, model, color, os, pen)
#         self.battery_life = battery_life
#
#     def get_info(self):
#         return self.battery_life
#
# r1 = RedMi('13C', 'redmi', 'black', 'android', '1 p', '4000A')
# print(r1.get_info())

# class Faxer:
#     def scaner(self):
#         print('yuborildi')
#
#
# class Scaner:
#     def scaner(self):
#         print('scan')
#
#
# class MultiFunctionPrinter(Faxer, Scaner):
#     def printer(self):
#         print('print')
#
# printer = MultiFunctionPrinter()
# printer.scaner()
# printer.send()
# printer.printer()
# class Phone:
#     def __init__(self, name, model, color, os):
#         self.name = name
#         self.model = model
#         self.color = color
#         self.os = os
#
#     def get_info(self):
#         return self.name
#
#
# class Android(Phone):
#     def __init__(self, name, model, color, os, pen):
#         super().__init__(name, model, color, os)
#         self.pen = pen
#
#     def get_info(self):
#         return self.pen
#
# class RedMi(Android):
#     def __init__(self, name, model, color, os, pen, battery_life):
#         super().__init__(name, model, color, os, pen)
#         self.battery_life = battery_life
#
#     def get_info(self):
#         return self.battery_life
#
# r1 = RedMi('13C', 'redmi', 'black', 'android', '1 p', '4000A')
# print(r1.get_info())
# #
# hayvonlar = ['it', 'mushuk', 'sigir', "qo'y", 'quyon', 'mushuk']
# hayvonlar.remove("mushuk")
# print(hayvonlar)
#
# bozorlik = ["yog'", "un", "shakar", "grechka"]
# print(bozorlik)
# mahsulot = bozorlik.pop(2)
# print(mahsulot)
# print(bozorlik)
# #
# bozorlik = ["yog'", "un", "banan", "shakar", "limon"]
# mahsulot = bozorlik.pop(4)
# print("men " + mahsulot + " sotib oldim")
# print("Sotilmagan mahsulotlar: ", bozorlik)
# #
# List bilan ishlash
#
# cars = ["bmw", "mercedes benz", "volvo", "general motors", "tesla", "audi", "cycle"]
# cars.sort()
# cars.reverse()
# cars.sort(reverse=True)
# print(sorted(cars, reverse=True))
# len(cars)
#
# sonlar = [12, 34, 54, 76, 786, 4, 32, -5, -7.5]
# print(sorted(sonlar))
# sonlar.sort(reverse=True)
# len(sonla
# #
# class Talaba:
#     def __init__(self, name, age, course, fakul, malumot_yili):
#         self.name = name
#         self.age = age
#         self.course = course
#         self.fakul = fakul
#         self.malumot_yili = malumot_yili
#
#     def get_info(self):
#         return f"Talaba: {self.name}, \nyoshi: {self.age}, \nkursi: {self.course}, \nfakulteti: {self.fakul}, \nberilgan ma'lumot yili: {self.malumot_yili}"
#
#     def update(self, olingan_malumot):
#         self.olingan_malumot = olingan_malumot
#
# s1 = Talaba("Aziz", 20, 2, 2, 2023)
#
# print(s1.get_info())
#
sonlar = [12, 23, 31, 42]
total = 0
for son in sonlar:
    total+=son

print(total)

kopaytma = 1

for k in sonlar:
    kopaytma *= k

print(k)









