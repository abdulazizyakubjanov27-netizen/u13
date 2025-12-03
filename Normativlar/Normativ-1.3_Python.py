#a) Harorat tekshiruvchi.
temp = float(input("Haroratni kiriting(c): "))

if temp < 0:
    print("Sovuq kun, issiqroq kiying!")
elif 0 <= temp <= 20:
    print("Ob-havo yaxshi, lekin sal sovuq.")
else:
    print("Juda yaxshi ob-havo, zavqlaning!")
# b) futbolchini baholash
age = int(input("Futbolchini yoshini kiriting: "))
goals = int(input("O'yin davomidagi urgan gollar soni: "))

if age < 18:
    if goals >= 1:
        print("Yosh ist'edod!")
    else:
        print("Mashq qilish kerak.")
elif 18 <= age <= 35:
    if goals >= 3:
        print("Mashxur futbolchi!")
    else:
        print("Oddiy futbolchi.")
else:
    if goals >= 1:
        print("Mag'lubiyatsiz veteran!")
    else:
        print("Tajribali futbolchi.")