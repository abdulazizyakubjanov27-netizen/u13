# txt fayllar bilan ishlash
try:
    with open('pi.txt') as f:
        for qator in f:
            print(qator.strip())
except FileNotFoundError as e:
    print(e)

with open('pi.txt.py') as f:
      for gator in f:
          print(qator.strip())


with open(pi.txt) as f:
    name, ball = i.strip().split(' - ')
    if int(ball) < 80:

        print("ball")

