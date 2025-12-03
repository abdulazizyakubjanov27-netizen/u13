# # iterator
#
# # sequence -> iterable (list, string, tuple, range)
#
# sonlar = [1, 2, 3, 4, 5]
#
# sonlar = iter(sonlar)
#
# print(next(sonlar))
# print(next(sonlar))
# print(next(sonlar))
# print(next(sonlar))
# print(next(sonlar))
#
# for i in sonlar:
#     print(i)
# print("tugadi")
#
class Talaba:
    def __init__(self, name, age):
        self.name = name
        self.age = age

class Universitet:
    def __init__(self, name, location):
        self.name = name
        self.location = location
        self.talabalar = []

t1 = Talaba()
