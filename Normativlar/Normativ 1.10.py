'''''
import json

print('№1 Buyurtmalar va umumiy summa')
print('')
with open("les25.1.json", "r") as f:
    data = json.load(f)


total = 0
for order in data["orders"]:
    if order["status"] == "paid":
        total += order["total_price"]

print("Paid buyurtmalar jami summa:", total)
print('')

print("№2 Har bir buyurtmadagi mahsulotlar soni")
print('')

with open("les25.2.json", "r", encoding="utf-8") as f:
    data = json.load(f)


for order in data["orders"]:
    total_qty = 0
    for item in order["items"]:
        total_qty += item["qty"]

    print(f"Buyurtma {order['id']}: jami {total_qty} ta mahsulot")
print('')
print('№3. Talabalar va o‘rtacha ball')
print('')

with open("les25.3.json", "r", encoding="utf-8") as f:
    data = json.load(f)

for student in data["students"]:
    grades = student["grades"]
    sum1 = sum(grades) / len(grades)

    if sum1 > 80:
        print(f"{student['name']} - o'rtacha ball: {sum1}")
print('')
print('№4. Kategoriya va mahsulotlar soni')
print('')
with open("les25.4.json", "r", encoding="utf-8") as f:
    data = json.load(f)

for category in data["categories"]:
    name = category["name"]
    count = len(category["products"])
    print(f"{name}: {count} ta mahsulot")
print('')
print('№5. Eng qimmat mahsulotni topish')
print('')
with open("les25.4.json", "r", encoding="utf-8") as f:
    data = json.load(f)
max_price = 0
expensive_product = ""

for category in data["categories"]:
    for product in category["products"]:
        if product["price"] > max_price:
            max_price = product["price"]
            expensive_product = product["name"]

print(f"Eng qimmat mahsulot: {expensive_product} ({max_price})")
print('')
print('№6. Blog foydalanuvchilari va postlar soni')
print('')

