
# a = int(input("Birinchi sonni kiriting: "))
# b = int(input("Ikkinchi sonni kiriting: "))
# if a > b:
#     print(f"{a} soni {b} sonidan katta")
# elif b > a:
#     print(f"{b} soni {a} sonidan katta")
# else:
#     print(f"{a} va {b} sonlari teng")



# a = int(input("Son kiritng: "))
# if a > 0:
#     print(f"{a} soni musbat son")
# elif a < 0:
#     print(f"{a} soni manfiy son")
# else:
#     print(f"{a} soni nolga teng")
    


# a = int(input("Birinchi tomonni kiriting: "))
# b = int(input("Ikkinchi tomonni kiriting: "))
# c = int(input("Uchinchi tomonni kiriting: "))

# if a<b+c and b<a+c and c<a+b:
#     print("Uchburchak hosil bo'ladi")
# else:
#     print("Uchburchak hosil bo'lmaydi")


# a = int(input("Birinchi sonni kiriting: "))
# b = int(input("Ikkinchi sonni kiriting: "))
# c = input("Bitta amal kiriting (* , + , -, /): ")
# if c == "*":
#     print(f"{a} * {b} = {a*b}")
# elif c == "+":
#     print(f"{a} + {b} = {a+b}")
# elif c == "-":
#     print(f"{a} - {b} = {a-b}")
# elif c == "/":
#     if b != 0:
#         print(f"{a} / {b} = {a/b}")
#     else:
#         print("Nolga bo'lish mumkin emas")



# 5 ball otgan dars bilan 17 ball

# i = 10
# while i > 0:
#     print(i)
#     i -= 1
# print("Start")


# n = int(input("Son kiriting: "))
# i = 1
# yigindd = 0
# while i < n:
#     if i % 2 == 0:
#         print(i)
#         yigindd += i
#     i += 1    

# print(f"Yigindi: {yigindd}")


# n = int(input("Son kiriting: "))
# i = 1
# faktarial = 1
# while i <= n:
#     faktarial *= i
#     i += 1
# print(f"Faktorial: {faktarial}")



# 17 + 5 == 22 ball hozrcha

# uy ishi

ball = float(input("Ball (0-100): "))

if ball < 0 or ball > 100:
    print("Noto'g'ri ball!")
elif ball >= 90:
    print("Baho: 5")
elif ball >= 70:
    print("Baho: 4")
elif ball >= 50:
    print("Baho: 3")
else:
    print("Baho: 2")


yil = int(input("Yilni kiriting: "))

if (yil % 4 == 0 and yil % 100 != 0) or yil % 400 == 0:
    print(f"{yil} kabisa yili")
else:
    print(f"{yil} kabisa yili emas")


yigindi = 0
soni = 0

while True:
    son = float(input("Son kiriting (0 - to'xtash): "))
    if son == 0:
        break
    yigindi += son
    soni += 1

print("Yig'indi:", yigindi)
print("Kiritilgan sonlar soni:", soni)


for i in range(1, 31):
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)


n = int(input("Son kiriting: "))

if n <= 1:
    print("Tub son emas")
else:
    tub = True
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            tub = False
            break
    if tub:
        print("Tub son")
    else:
        print("Tub son emas")