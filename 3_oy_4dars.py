# ismlar = ["Ali", "Valijon", "Hasan", "Husan", "Olim"]
# print(len(ismlar))
# print(ismlar[0])
# print(ismlar[-1])

# Royxat =[72, 85, 90, 65, 100]
# print(sum(Royxat)/len(Royxat))
# print(max(Royxat))
# print(min(Royxat))
# print(sorted(Royxat))


# nomlar = []
# for i in range(5):
#     nom = input(f"{i+1}-nomni kiriting: ")
#     nomlar.append(nom)

# nomlar.insert(0, "Marketda")
# nomlar.pop()
# print(nomlar)



# haftakunlari = ("Dushanba", "Seshanba", "Chorshanba", "Payshanba", "Juma", "Shanba", "Yakshanba")
# print(haftakunlari[2])
# print(len(haftakunlari))



# x = int(input("x koordinatasini kiriting: "))
# y = int(input("y koordinatasini kiriting: "))
# nuqta = (x, y)
# print((x**2 + y**2)**0.5)

# t = (10,4,8,1)
# print(max(t))
# print(min(t))
# print(sum(t))
# print(sorted(t))



# # 22 + 5 == 27 ball




# ism = []
# ball = []
# n = int(input("Nechta talabani kiritmoqchisiz: "))
# for i in range(n):
#     ism = input(f"{i+1}-talabaning ismini kiriting: ")
#     ball = float(input(f"{ism}ning ballini kiriting: "))
#     ism.append(ism)
#     ball.append(ball)
#     if ball < 0 or ball > 100:
#         print("Noto'g'ri ball!")
# print(f"Talabalar soni: {len(ism)//2}")
# print(f"Talabalar ro'yxati: {ism[::2]}")
# print(f"Eng yuqori ball: {max(ball[1::2])}")
# print(f"Eng past ball: {min(ball[1::2])}")
# print(f"Ballar tartibi: {sorted(ball[1::2])}")
# print(f"Eng yuqori ball olgan talaba: {ism[ball.index(max(ball[1::2]))-1]}")
# print(f"Talabalar o'rtacha balli: {sum(ball[1::2])/len(ball[1::2])}")













# n = int(input("n: "))
# sonlar = []
# juftlar = []
# for i in range(n):
#     x = int(input("Son: "))
#     sonlar.append(x)
#     if x % 2 == 0:
#         juftlar.append(x)

# print("Juftlar:", juftlar)
# print("Soni:", len(juftlar))
# if juftlar:
#     print("O'rtachasi:", sum(juftlar) / len(juftlar))
# else:
#     print("Juft son yo'q")



# n = int(input("n: "))
# sonlar = []
# for _ in range(n):
#     sonlar.append(int(input("Son: ")))

# print("Teskari:", sonlar[::-1])
# print("O'sish:", sorted(sonlar))
# print("Kamayish:", sorted(sonlar, reverse=True))



# gap = input("Gap: ")
# sozlar = gap.split()

# print("So'zlar soni:", len(sozlar))
# print("Eng uzun so'z:", max(sozlar, key=len))
# print("Teskari:", " ".join(sozlar[::-1]))



# x = float(input("x: "))
# y = float(input("y: "))
# nuqta = (x, y)

# masofa = (x ** 2 + y ** 2) ** 0.5
# print("Masofa:", masofa)

# a, b = nuqta
# print("x =", a, "y =", b)





# talabalar = [("Ali", 85), ("Vali", 92), ("Aziza", 78)]

# jami = 0
# eng_yuqori = talabalar[0]
# for ism, ball in talabalar:
#     print(ism, ball)
#     jami += ball
#     if ball > eng_yuqori[1]:
#         eng_yuqori = (ism, ball)

# print("Eng yuqori:", eng_yuqori[0], eng_yuqori[1])
# print("O'rtacha:", jami / len(talabalar))


# Uy ishi 


# nuqta = eval(input("Nuqta (x, y) kiriting, masalan (3, 4): "))
# x, y = nuqta  
# masofa = (x ** 2 + y ** 2) ** 0.5
# print(f"x={x}, y={y}")
# print("Koordinata boshidan masofa:", masofa)


# talabalar = [("Ali", 85), ("Vali", 92), ("Aziza", 78)]
# yigindi = 0
# eng_ism, eng_ball = "", 0

# for ism, ball in talabalar:
#     print(ism, ball)
#     yigindi += ball
#     if ball > eng_ball:
#         eng_ball = ball
#         eng_ism = ism

# print("Eng yuqori ball:", eng_ism, eng_ball)
# print("O'rtacha ball:", yigindi / len(talabalar))




# sonlar = [5, 12, 8, 20, 15]

# nusxa = sonlar[:]
# nusxa.sort()
# print(" Javob:", nusxa[-2])
# katta = max(sonlar)
# ikkinchi = sonlar[0] if sonlar[0] != katta else sonlar[1]

# for s in sonlar:
#     if s != katta and s > ikkinchi:
#         ikkinchi = s

# print(" Javob:", ikkinchi)



# asl = [1, 2, 2, 3, 1]
# yangi = []

# for x in asl:
#     if x not in yangi:
#         yangi.append(x)

# print(yangi)  



# royxat = [64, 34, 25, 12, 22, 11, 90]
# n = len(royxat)

# for i in range(n - 1):
#     for j in range(n - 1 - i):
#         if royxat[j] > royxat[j + 1]:
#             royxat[j], royxat[j + 1] = royxat[j + 1], royxat[j]

# print(royxat)


