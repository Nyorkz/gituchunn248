# with open("git_darsi\\sozlar.txt", encoding="utf-8") as f:
#     qatorlar = f.readlines()
#     print("Qatorlar soni:", len(qatorlar))

#     enguzun = ""
#     for i in qatorlar:
#         soz = i.strip()
#         if len(soz) > len(enguzun):
#             enguzun = soz

#     print("Eng uzun so'z:", enguzun,"qatori: ", len(enguzun))
    


# with open("git_darsi\\kitob.txt", "w", encoding="utf-8") as k:
#     k.write("Hujum\n")
#     k.write("Ajdarho\n")
#     k.write("HarryPotter\n")
# with open("git_darsi\\kitob.txt", encoding="utf-8") as k:
#     qatorlar = k.readlines()
#     print(qatorlar)
# with open("git_darsi\\kitob.txt", "a", encoding="utf-8") as k:
#     k.write("Olmas uzuk\n")
#     k.write("Olmas odam\n")
# with open("git_darsi\\kitob.txt",  encoding="utf-8") as k:
#     hammaqatorlar = k.readlines()
#     print(len(hammaqatorlar))

# f = open("git_darsi\\sonlar.txt")
# sonlar = []

# for qator in f:
#     sonlar.append(int(qator))

# f.close()

# print("Yig'indi:", sum(sonlar))
# print("Max:", max(sonlar))
# print("O'rtacha:", sum(sonlar) / len(sonlar))

# with open("git_darsi\\baholar.txt", encoding="utf-8") as f, \
#      open("git_darsi\\otganlar.txt", "w", encoding="utf-8") as otgan, \
#      open("git_darsi\\qoldi.txt", "w", encoding="utf-8") as qoldi:
#     for qator in f:
#         qator = qator.strip()
#         if not qator:
#             continue
#         ism, ball = qator.split(",")
#         if int(ball) > 70:
#             otgan.write(qator + "\n")
#         else:
#             qoldi.write(qator + "\n")
    


# with open("git_darsi\\matn.txt", encoding="utf-8") as f:
#     matn = f.read()

# print("Qatorlar:", len(matn.splitlines()))
# print("So'zlar:", len(matn.split()))
# print("Belgilar:", len(matn))


# with open("git_darsi\\kundalik.txt", "a", encoding="utf-8") as f:
#     while True:
#         gap = input("Gap kiriting: ")
#         if gap == "chiqish":
#             break
#         f.write(gap + "\n")

# with open("git_darsi\\kundalik.txt", encoding="utf-8") as f:
#     print("Yozuvlar soni:", len(f.readlines()))


# def nusxa(manba, nishon):
#     try:
#         with open(manba, encoding="utf-8") as f:
#             qatorlar = f.read().splitlines()
#     except FileNotFoundError:
#         return False

#     with open(nishon, "w", encoding="utf-8") as f:
#         for qator in reversed(qatorlar):
#             f.write(qator + "\n")
#     return True


# print(nusxa("git_darsi\\matn.txt", "git_darsi\\teskari.txt")) 
# print(nusxa("git_darsi\\yoq.txt", "git_darsi\\teskari.txt"))    