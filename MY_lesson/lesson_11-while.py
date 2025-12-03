# 1
balans = 100000
while balans > 0:
     amount = int(input(f"Balansingiz {balans}$. Qancha yechmoqchisiz ... "))
     balans = balans - amount
     pul_yechish = input("Yana pul yechishni xoxlaysizmmi (ha, yoq) ... ")
     if pul_yechish.lower() == 'yoq':
         print(f"Xisobingizda {balans}$ mablag' qoldi")
         break


# 2

total = 0

while True:
     item = input("Maxsulot narxini kiriting yoki 'Stop' deb yozing:  ...  ")
     if item.lower() == 'stop':
         print(f"Barcha maxsulot narxi {total} ")
         break
     total += int(item)

# 3
goal = 0
while True:
     qadam = int(input("Bugun necha qadam yurdingiz ... "))
     goal += qadam
     if goal >= 10000:
         print(f"Tabriklaymiz siz {goal} qadam bosdingiz !!!")
         break

# 4
month = 1
pay_month = 1
while month <= 12:
     status = input(f"{month} - oy ijarasini to'ladingizmi (ha,yoq) ... ")
     if status.lower() == 'yoq':
         print(f"{pay_month} oy ijarasini to'lang !!! ")
     else:
         print(f"{pay_month} ijarasini to'ladingiz ")
         pay_month += 1
         month += 1


# 5

pul = 0
while True:
     money_add = int(input("Qancha pul qo'shmoqchisiz ... "))
     pul += money_add
     if pul >= 5000000:
         print(f"Maqsadli pul rejasi yig'ildi.{pul} Hammaga raxmat !!!")
         break

# 6

n = int(input("Nechta ishchi ish soati kiritilsin ... "))
i = 1
dict_ismlar = {}
dict_ismlar2 = {}
while n >= i:
     ishchi_ism = input("Ismini kiriting ")
     ishchi_soati = int(input("Necha soat ishlagan ?"))

     if ishchi_soati < 40:
        dict_ismlar.update({ishchi_ism: ishchi_soati})
     else:
         dict_ismlar2.update({ishchi_ism: ishchi_soati})
     i += 1
print(f"{dict_ismlar} ishchingiz 40 soatdan kam ishlagan !!!")
print(f"{dict_ismlar2} ishchingiz 40 soatdan kop ishlagan !!!")
for k,v in dict_ismlar.items():
     print(k," ishchingiz ",v ,"soat ishlagan. 40 soatdan kam ishlagan ")
for k,v in dict_ismlar2.items():
     print(k," ishchingiz", v ," soat ishlgan. 40 soatdan kop ishlagan ")

# 7
vazifa = []
while True:
    ish_jadvali = input("Har bir ishni kiriting yoki 'exit ' deb yozing ... ")

    if ish_jadvali.lower() =='exit':
        break
    else:
        vazifa.append(ish_jadvali)

for i in vazifa:
    print(f"Vazifalar --- {i}")