#sonlar = list(range(1, 10))
#print(sonlar)

#kv_sonlar = list(map(lambda x: x ** 2, sonlar))
#print(kv_sonlar)

#matn = "salom123"
#result = list(map(lambda x:x.isalpha(), matn))
#print(result)

#import random as r

#sonlar = r.sample(range(1000000000000), 100000)
#print(sonlar)
#juft_sonlar = list(filter(lambda x: x % 2 == 0, sonlar))
#print(len(juft_sonlar)/len(sonlar))

def factorial(number):
    if number == 1:
        return 1
    else:
        return number * factorial(number - 1)

print(factorial(7))


def sana(n):
    print(n)
    if n == 1:
        return 1
    sana(n - 1)
