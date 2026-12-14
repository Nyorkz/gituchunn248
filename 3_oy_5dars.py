# n = [1, 1, 2, 3, 11, 4, 4, 4, 4]
# print(set(n))

# n1 = ["assalom"]
# print(len(set(n1)))

# n = int(input("Son kiriting: "))
# sonlar = set()
# takror = False
# for i in range(n):
#     a = int(input("Sonlarni kiriting: "))
#     if a in sonlar:
#         takror = True
#     sonlar.add(a)
#     if not takror:
#         print("Takrorlanmagan sonlar:", sonlar)
# print(sonlar)



# royxat = [1,1,2,3,11,4,4,4,4]
# count = {}
# for i in royxat:
#     if i in count:
#         count[i] += 1
#     else:
#         count[i] = 1

# for son, soni in count.items():
#     if soni == 1:
#         print(son)




# a = {1, 2, 3, 4, 5}
# b = {4, 5, 6, 7}

# print("Birlashma:", a | b)
# print("Kesishma:", a & b)
# print("A - B:", a - b)
# print("B - A:", b - a)
# print("Simmetrik ayirma:", a ^ b)


# guruh1 = {"Ali", "Vali", "Behruz", "Sardor", "Aziz"}
# guruh2 = {"Aziz", "Behruz", "Jasur", "Dilshod"}

# umumiy = guruh1 & guruh2
# print("Ikkala guruhda bor:", *umumiy)


# gap1 = input("1-gap: ")
# gap2 = input("2-gap: ")

# s1 = set(gap1.lower().split())
# s2 = set(gap2.lower().split())

# print(*(s1 ^ s2))



# UY ishi

# n = int(input("n: "))
# s = [int(input()) for _ in range(n)]

# if len(s) != len(set(s)):
#     print("Takrorlanuvchi son bor")
#     takror = {x for x in s if s.count(x) > 1}
#     print("Takrorlangan sonlar:", sorted(takror))
# else:
#     print("Takrorlanuvchi son yo'q")



# g1 = {"Ali", "Vali", "Sardor", "Dilnoza"}
# g2 = {"Vali", "Dilnoza", "Madina", "Jasur"}

# print("Ikkala guruhda:", g1 & g2)
# print("Faqat 1-guruhda:", g1 - g2)
# print("Jami noyob talabalar:", len(g1 | g2))


# g1 = input("1-gap: ").lower().split()
# g2 = input("2-gap: ").lower().split()

# natija = set(g1) ^ set(g2)
# print(sorted(natija))


# gap = input("Gap: ").lower()
# unlilar = {"a", "e", "i", "o", "u"}

# ishlatilgan = set(gap) & unlilar
# print("Har xil unlilar soni:", len(ishlatilgan))
# print("Ishlatilmaganlar:", sorted(unlilar - ishlatilgan))




# royxat = [3, 1, 3, 2, 1]
# korilgan = set()
# natija = []

# for x in royxat:
#     if x not in korilgan:
#         korilgan.add(x)
#         natija.append(x)

# print(natija) 