# # a = input()
# # b =int(input("Yoshingizni kiriting: "))
# # print("Salom: " + a + " Siz " + str(b) + " yoshdasiz")



# # a = int(input("Radiusni kiriting: "))
# # print("Aylananing yuzi:", 3.14 * a * a)


# # a = int(input("Soniyani kiriting: "))
# # print("Soat:", a // 60, "Minut:", a % 60, "Sekund:", a % 60)


# # a = int(input("Bitta son kiriting: "))
# # print("Natija: ", a // 10 + a % 10)

# foiz = float(input("Chegirma foizini kiriting (%): "))
# nom1 = input("1-mahsulot nomi: ")
# narx1 = float(input("1-mahsulot narxi: "))
# soni1 = int(input("1-mahsulot soni: "))
# nom2 = input("2-mahsulot nomi: ")
# narx2 = float(input("2-mahsulot narxi: "))
# soni2 = int(input("2-mahsulot soni: "))
# pul = float(input("Berilgan pul: "))

# jami1 = narx1 * soni1
# jami2 = narx2 * soni2
# oraliq = jami1 + jami2
# chegirma = oraliq * foiz / 100
# tolov = oraliq - chegirma
# qaytim = pul - tolov

# print("\n----- CHEK -----")
# print(f"{nom1}: {narx1:.2f} x {soni1} = {jami1:.2f}")
# print(f"{nom2}: {narx2:.2f} x {soni2} = {jami2:.2f}")
# print("--------------------")
# print(f"Oraliq jami: {oraliq:.2f}")
# print(f"Chegirma ({foiz:.0f}%): -{chegirma:.2f}")
# print(f"To'lov: {tolov:.2f}")
# print(f"Berilgan pul: {pul:.2f}")
# print(f"Qaytim: {qaytim:.2f}")
# print("Behruz market sana: 2026-4-12 Xaridingiz uchun rahmat!")




# # hozrcha ball 7 + 5 



#misol 1
# sekund = int(input("Sekundlar sonini kiriting: "))

# soat = sekund // 3600
# daqiqa = (sekund % 3600) // 60
# sek = sekund % 60

# print(f"{soat} soat {daqiqa} daqiqa {sek} sekund")




# misol 2

# c = float(input("Selsiy gradusini kiriting: "))
# f = c * 9 / 5 + 32
# print(f"{c} °C = {f:.1f} °F")


# misol 3

# summa = int(input("Summani kiriting: "))

# n50 = summa // 50000
# qoldiq = summa % 50000

# n10 = qoldiq // 10000
# qoldiq = qoldiq % 10000

# n1 = qoldiq // 1000
# qoldiq = qoldiq % 1000

# print(f"50 000 so'mlik: {n50} ta")
# print(f"10 000 so'mlik: {n10} ta")
# print(f"1 000 so'mlik: {n1} ta")

# if qoldiq > 0:
#     print(f"Qoldiq (1000 ga bo'linmaydi): {qoldiq} so'm")

#misol 4

# b1 = float(input("1-fan bahosi: "))
# b2 = float(input("2-fan bahosi: "))
# b3 = float(input("3-fan bahosi: "))
# b4 = float(input("4-fan bahosi: "))

# ortacha = (b1 + b2 + b3 + b4) / 4

# print(f"O'rtacha ball: {ortacha:.2f}")
# print(f"Yaxlitlangan: {round(ortacha)}")


# misol 5
# soz = input("Bitta so'z kiriting: ")

# print(f"Katta harflarda: {soz.upper()}")
# print(f"Kichik harflarda: {soz.lower()}")
# print(f"Uzunligi: {len(soz)}")
# print(f"Birinchi harf: {soz[0]}")
# print(f"Oxirgi harf: {soz[-1]}")


