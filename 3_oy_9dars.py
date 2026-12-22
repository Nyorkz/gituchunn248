# while True:
#     try:
#         a = float(input("a = "))
#         b = float(input("b = "))
#         print("Natija:", a / b)
#         break
#     except ValueError:
#         print("Son kiriting")
#     except ZeroDivisionError:
#         print("Nolga bo'lib bo'lmaydi")


# royxat = ["olma","anor","banan","bananlar"]
# try:
#     indeks = int(input("Indeksni kiriting: "))
#     print("Element:", royxat[indeks])
# except ValueError:
#     print("Indeks butun son bo'lishi kerak")
# except IndexError:
#     print("Bunday indeks yo'q")


# while True:
#     try:
#         b = int(input("Ball kiriting: "))
#         if b > 0 or b <= 100:
#             print("Baho mutosib")
#             if b < 80 or b <= 100:
#                 print("Sizning bahoyingiz 5")
#                 break
#     except ValueError as e:
#         print("Iltimos raqam kiriting: ")  
#     finally:
#         print("Imtihon balingizni kiritganiz uchun rahmat ")

#Uy ishi
# while True:
#     try:
#         raqam = int(input("Raqam: "))
#         if 100000000 <= raqam <= 999999999:   
#             print("To'g'ri")
#             break
#         print("Noto'g'ri raqam")
#     except ValueError:
#         print("Noto'g'ri raqam")

# mevalar = ["olma", "banan", "uzum"]

# try:
#     i = int(input("Indeks: "))
#     print(mevalar[i])
# except ValueError:
#     print("Son kiriting")
# except IndexError:
#     print("Bunday indeks yo'q")
# finally:
#     print("Tekshiruv tugadi")

# # def kvadrat(a):
# #     return a * a

# # def tortburchak(a, b):
# #     return a * b

# # def doira(r):
# #     return 3.14 * r * r //geo boshqa papkada bolgani uchun ichidegi formulasi

# import geo

# print(geo.kvadrat(5))
# print(geo.tortburchak(4, 6))
# print(geo.doira(3))

# import random

# parol = ""
# for i in range(4):
#     parol += random.choice("abcdefgh")
#     parol += random.choice("0123456789")

# print(parol)


# from datetime import date

# bugun = date.today()
# tugilgan_kun = date(2027, 3, 15) 

# print((tugilgan_kun - bugun).days, "kun qoldi")