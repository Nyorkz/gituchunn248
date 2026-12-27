# import json
# def nusxa_ol(manba, nishon):
#     try:
#         with open(manba, 'rb') as f:
#             malumot = f.read()
#     except FileNotFoundError:
#         return 0

#     with open(nishon, 'wb') as f:
#         f.write(malumot)

#     return len(malumot)


# print(nusxa_ol('rasm.jpg', 'nusxa.jpg'), "bayt nusxalandi")



# try:
#     with open('kontaktlar.json', 'r', encoding='utf-8') as f:
#         kontaktlar = json.load(f)
# except FileNotFoundError:
#     kontaktlar = {}

# ism = input("Ism: ")
# telefon = input("Telefon: ")
# kontaktlar[ism] = telefon

# with open('kontaktlar.json', 'w', encoding='utf-8') as f:
#     json.dump(kontaktlar, f, ensure_ascii=False, indent=4)

# print("Jami kontaktlar:", len(kontaktlar))



# with open('git_darsi\\talabalar.json', 'r', encoding='utf-8') as f:
#     talabalar = json.load(f)

# eng_yaxshi = talabalar[0]
# yigindi = 0
# otganlar = []

# for t in talabalar:
#     yigindi += t['ball']
#     if t['ball'] > eng_yaxshi['ball']:
#         eng_yaxshi = t
#     if t['ball'] > 70:
#         otganlar.append(t)

# print("Eng yuqori ball:", eng_yaxshi['ism'], eng_yaxshi['ball'])
# print("O'rtacha ball:", yigindi / len(talabalar))

# with open('otganlar.json', 'w', encoding='utf-8') as f:
#     json.dump(otganlar, f, ensure_ascii=False, indent=4)




# def saqla(malumot):
#     with open('sozlamalar.json', 'w', encoding='utf-8') as f:
#         json.dump(malumot, f, ensure_ascii=False, indent=4)


# try:
#     with open('sozlamalar.json', 'r', encoding='utf-8') as f:
#         sozlamalar = json.load(f)
# except FileNotFoundError:
#     sozlamalar = {'til': 'uz', 'tema': 'yorug', 'ovoz': '50'}
#     saqla(sozlamalar)

# kalit = input("Kalit (til, tema, ovoz): ")

# if kalit in sozlamalar:
#     sozlamalar[kalit] = input("Yangi qiymat: ")
#     saqla(sozlamalar)
# else:
#     print("Bunday kalit yo'q")

# print("Hozirgi holat:", sozlamalar)





# def xavfsiz_oqi(fayl_nomi):
#     try:
#         with open(fayl_nomi, 'r', encoding='utf-8') as f:
#             return json.load(f)
#     except FileNotFoundError:
#         print("Fayl topilmadi")
#         return None
#     except json.JSONDecodeError:
#         print("JSON xato")
#         return None


# print(xavfsiz_oqi('talabalar.json'))
# print(xavfsiz_oqi('yoq_fayl.json'))