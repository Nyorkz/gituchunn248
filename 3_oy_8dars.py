# sozlar = ["olma", "nok", "banan", "uzum", "shaftoli"]
# saralangan_sozlar = sorted(sozlar, key=lambda x: ( x[-1]))
# saralash = sorted(sozlar, key=lambda x: len(x))
# print(saralangan_sozlar)
# print(saralash)


# harorat = [-5,0,12,30]
# farengeytga = list(map(lambda f: f*9/5+32, harorat))
# print(farengeytga)
# farengeyt_birlik = list(map(lambda f: f"{f * 9/5 + 32}F", harorat))
# print(farengeyt_birlik)


# ismlar = ["ali", "VaLi","AZIZA"]
# togri = list(map(lambda e: e.upper(), ismlar))
# print(togri)


# juft = list(filter(lambda i: i % 2 == 0, range(1,47)))
# print(juft)


# sonlar = [-1,-99,4,4,7,-3,8]
# kvadrat = list(filter(lambda i: i > 0 , sonlar))
# kvadrat1 = list(map(lambda d: d ** 2, kvadrat))
# print(kvadrat)
# print(kvadrat1)



# royxat =[{ "nom": "Behruz", "yosh": 18},
#          { "nom": "Ali", "yosh": 18},
#          { "nom": "Vali", "yosh": 11},
#          { "nom": "Sodr", "yosh": 10},
#          { "nom": "Umar", "yosh": 67}]

# kottala = list(filter(lambda m: m["yosh"] >= 18 , royxat))
# for m in kottala:
#     print(m["nom"],m["yosh"])


# from functools import reduce

# royxat = [
#     {"nom": "Behruz", "ball": [45, 65, 78, 89, 67]},
#     {"nom": "Ali", "ball": [78, 45, 32, 46, 78]},
#     {"nom": "Vali", "ball": [98, 77, 32, 33, 42]},
#     {"nom": "Sodr", "ball": [34, 59, 21, 32, 90]},
#     {"nom": "Umar", "ball": [67, 100, 47, 61, 78]},
# ]

# ortacha = list(map(lambda x: (x["nom"], sum(x["ball"]) / len(x["ball"])), royxat))
# print("O'rtacha ballar:", ortacha)


# otganlar = list(filter(lambda x: x[1] > 60, ortacha))
# print("O'tganlar:", otganlar)

# reyting = sorted(ortacha, key=lambda x: x[1], reverse=True)
# print("Reyting:", reyting)

# guruh_ortacha = sum(x[1] for x in ortacha) / len(ortacha)
# print("Guruh o'rtachasi:", guruh_ortacha)



# from functools import reduce
# baholar = [45, 82, 60, 91, 38, 75]
# filtercha = list(filter(lambda x: x >= 60, baholar ))
# print(filtercha)
# bahogaqoshish = list(map(lambda m: m + 5, filtercha))
# print(bahogaqoshish)
# yigindi = reduce(lambda a, b: a + b, bahogaqoshish)
# ortacha = yigindi / len(bahogaqoshish)
# print(ortacha)  


# UY ishi
# def qollash(f, royxat):
#     natija = []
#     for x in royxat:
#         natija.append(f(x))
#     return natija

# print(qollash(abs, [-2, 3])) 

# def qosh(a, b):
#     return a + b

# def ayir(a, b):
#     return a - b

# def kopaytir(a, b):
#     return a * b

# def bol(a, b):
#     if b == 0:
#         return "0 ga bolish mumkin emas"
#     return a / b

# def daraja(a, b):
#     return a ** b

# amallar = {"+": qosh, "-": ayir, "*": kopaytir, "/": bol, "**": daraja}

# a = int(input("a = "))
# b = int(input("b = "))
# amal = input("amal: ")

# print(amallar[amal](a, b))

# from functools import reduce

# sozlar = ["Men", "Python", "o'rganyapman"]
# gap = reduce(lambda a, b: a + " " + b, sozlar)
# print(gap)


# sozlar = ["olma", "tarvuz", "nok"]
# eng_uzun = reduce(lambda a, b: a if len(a) >= len(b) else b, sozlar)
# print(eng_uzun)

# narxlar = [50000, 120000, 80000, 200000, 30000]

# arzonlar = list(filter(lambda n: n < 100000, narxlar))
# print(sum(arzonlar))  