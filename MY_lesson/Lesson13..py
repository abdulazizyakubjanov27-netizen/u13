#1
balance = 1000
vivod = 0
while balance > 0:
    try:
        amount = int(input(f"Balansingiz: ${balance}. Qancha yechmoqchisiz? "))
        if amount < 0:
            raise ValueError('Musbat son kiritish kerak')
        if amount > balance:
            raise ValueError('Balansdagi qoldiqdan katta bolmagan son kiritish kerak')
    except ValueError as e:
        print(f'Xatolik: {e}')
    else:
        balance -= amount
        vivod += 1
print(f'Balans qoldigi - {balance}$\nSiz pulni {vivod}-marta yechdingiz')

#2
total = 0
while True:
    try:
        item = input("Mahsulot narxini kiriting yoki 'stop' deb yozing: ")
        if not (item.isdigit() or item.lower() == 'stop'):
            raise ValueError("Faqat sonlar kiritilsin yoki 'stop' deb yozilsin")
    except ValueError as e:
        print(f'Xatolik: {e}')
    else:
        if item.isdigit():
            total += int(item)
        else:
            break
print(f'Umummiy narx: {total}')

#3
goal = 10000
kun = 0
while goal > 0:
    try:
        masofa = int(input("Qancha masofa yurdingiz>>>"))
        if masofa < 0:
            raise ValueError('Musbat son kiritishingiz kerak>>>')
    except ValueError as e:
        print(f'Xatolik : {e}')
    else:
        goal -= masofa
        kun += 1
print(f'Siz 10000-qadamni {kun}-kunda bosib otdingiz')

#4
month = 1
paid_months = 0
javob = ['ha', 'yo\'q']
while month <= 12:
    status = input(f'{month}-oy ijarani to\'ladingizmi?(ha/yo\'q): ')
    try:
        if not status.lower() in javob:
            raise ValueError('Faqat ha yoki yo\'q deb javob qaytarish kerak')
    except ValueError as e:
        print(f'Xatolik: {e}')
    else:
        if status == 'ha':
            paid_months += 1
        month += 1
print(f"Siz {paid_months} oy ijarani to\'ladingiz")

#5
target = 5000000
i = 0
while target >= 0:
    try:
        g = int(input("Qancha kiritmoqchisiz?>>>"))
        if g < 0:
            raise ValueError('Musbat son kiriting')
    except ValueError as e:
        print(f'Xatolik {e}')
    else:
        target -= g
        i += 1
print(f'Siz {i} urunishda yigdingiz')

#6
n = input("Nechta ishchi ish soati kiritilsin? ")
i = 1
while n:
    try:
        hour = int(input(f'{i}-chi ishchi qancha soat ishladi?>>>'))
        if hour < 0:
            raise ValueError('Musbat son kiritish kerak')
    except ValueError as e:
        print(f'Xatolik: {e}')
    else:
        if hour < 40:
            print(f'{i}-siz kam ishlagansiz!')
        else:
            print(f'{i}-siz ish soatini bajargansiz')
        i += 1

#7
jobs = []
while True:
    try:
        item = input("Ishni kiriting: ")
    except ValueError as e:
        print(f'Xatolik: {e}')
    else:
        if item.lower() == 'exit':
            break
        else:
            jobs.append(item)
print(jobs)