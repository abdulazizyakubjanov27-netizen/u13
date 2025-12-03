#Lesson 6 normativ
# bosh_toplam = {}
# bosh_toplam = {2, 4, 6, 8, 2, 8, 35, 64, 35, 32}
# bosh_toplam.discard(35)
# print(bosh_toplam)
# toplam_1 = {1, 2, 3, 4, 5}
# toplam_2 = {4, 5, 6, 7, 8}
# overall = toplam_1.union(toplam_2)
# print("too 2 have: ", overall)
# overall_2 = toplam_1.intersection(toplam_2)
# print("too 2 have: ", overall_2)
#only_one = toplam_2.difference(toplam_1)
#print(only_one)
#print(toplam_1 != toplam_2)
# 1️⃣ Boshlang‘ich ma’lumot (tayyor dict)
#    ```python
#    students = {
#        "student1": {"name": "Ali", "age": 20, "grade": "B"},
#        "student2": {"name": "Laylo", "age": 22, "grade": "A"},
#        "student3": {"name": "Sardor", "age": 19, "grade": "C"}
#    }
# 2️⃣ Bitta elementni yangilash
# • "student2" ichidagi "grade" qiymatini "A+" ga o‘zgartiring.
# • .update() yoki to‘g‘ridan-to‘g‘ri students["student2"]["grade"] = "A+" usulidan foydalaning.
#
# 3️⃣ Yangi kalit qo‘shish (nested darajada)
# • "student3" ichiga "city": "Tashkent" nomli yangi juftlik qo‘shing.
# • .update() metodidan foydalaning.
#
# 4️⃣ Yangi talaba qo‘shish (tashqi darajada)
# • "student4" nomli yangi kalit yarating, qiymati dictionary bo‘lsin:
# python {"name": "Malika", "age": 21, "grade": "B", "city": "Fergana"}
#
# 5️⃣ Ma’lumotni chiqarish
# • Hamma talabalarni for sikl orqali chiqaring:
# Talaba: Ali, Yosh: 20, Bahosi: B ...
#
# 6️⃣ .update() orqali bir nechta qiymatni bir vaqtning o‘zida yangilash
# • "student1" uchun: {"grade": "A", "city": "Andijan"} ni .update() bilan yangilang.
#
# 7️⃣ O‘zgartirishdan oldingi va keyingi holatni solishtiring.
# • Yangilanishdan oldin va keyin print(students) qilib farqni ko‘ring.

