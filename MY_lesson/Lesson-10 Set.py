phone = {
    'Ali':"+998901233456"
}

ism  = input('ism kiriting>>>')
raqam = input('tel raqam kiritng>>>')

phone[ism] =raqam

while True:
    answer = input("davom etamizmi?(ha,yoq)")
    if answer.lower() == "yoq":
        break
    print(phone)