# lugat = { "Salom": "Hello", "Xayr": "Goodbye", "Rahmat": "Thank you", "Iltimos": "Please", "Ha": "Yes", "Yo'q": "No" }
# soz = input("So'z kiriting: ")
# if soz in lugat:
#     print(f"{soz} so'zi ingliz tilida: {lugat[soz]}")
# else:
#     print("Bu so'z lug'atda mavjud emas.")



# ozm = { "Ism": "Behruz", "Yosh": 18, "Shahar": "Toshkent", "Mamlakat": "O'zbekiston" }
# print(f"Ism: {ozm['Ism']}")
# print(f"Yosh: {ozm['Yosh']}")
# print(f"Shahar: {ozm['Shahar']}")
# print(f"Mamlakat: {ozm['Mamlakat']}")
    
# Menyu = {"osh": 15000, "shashlik": 20000, "somsa": 5000, "lag'mon": 12000}
# print(Menyu)
# taom = input("Qaysi taomni buyurtma qilasiz? ")

# for taom in range (Menyu):
#     if taom in Menyu:
#         nechta = int(input("Nechta buyurtma qilmoqchisiz? "))
#         jami = Menyu[taom] * nechta
#         print(f"{taom.capitalize()} narxi jami: {jami} so'm")
# else:
#     print("Xabar: bunday taom menyuda yo'q")

# Menyu = {
#     "1": "Kontakt qo'shish",
#     "2": "Ism bo'yicha qidirish",
#     "3": "Kontakt o'chirish",
#     "4": "Hammasini chiqarish",
#     "0": "Chiqish"
# }

# kontaktlar = {}
# raqamyangilash ={}

# while True:
#     print("\n--- MENYU ---")
#     for kalit, matn in Menyu.items():
#         print(f"{kalit}. {matn}")

#     tanlov = input("Tanlang: ")

#     if tanlov == "1":
#         ism = input("Ismni kiriting: ")
#         nomer = input("Raqamni kiriting: ")
#         kontaktlar[ism] = nomer
#         if ism == kontaktlar[ism]:
#             print("Kontakt mavjud uni raqamini yangilamoqchimisz:")
#             tanlovcha = input("Ha/Yoq  ")
#             if tanlovcha == "Ha":
#                 kontaktlar[ism] = nomer
#             else:
#                 print("Raqam ozgarmadi eskiligigacha qoldi: ", ism ,nomer)
#         else:    
#             print("Kontakt muvaffaqiyatli qo'shildi:", ism, nomer)

#     elif tanlov == "2":
#         qidiruv = input("Qidirmoqchi bo'lgan odam ismini yozing: ")
#         if qidiruv in kontaktlar:
#             print("Kontakt topildi:", qidiruv, kontaktlar[qidiruv])
#         else:
#             print("Kontakt mavjud emas!")

#     elif tanlov == "3":
#         ism = input("O'chirmoqchi bo'lgan kontakt ismi: ")
#         if ism in kontaktlar:
#             del kontaktlar[ism]
#             print("Kontakt o'chirildi.")
#         else:
#             print("Kontakt mavjud emas!")

#     elif tanlov == "4":
#         if kontaktlar:
#             for ism, nomer in kontaktlar.items():
#                 print(ism, "-", nomer)
#         else:
#             print("Kontaktlar ro'yxati bo'sh.")

#     elif tanlov == "0":
#         print("Dastur tugadi.")
#         break

#     else:
#         print("Noto'g'ri tanlov!")



# Uy ishi
# menu = {"choy": 5000, "somsa": 8000, "palov": 35000}


# for taom, narx in menu.items():
#     print(f"{taom} — {narx} so'm")


# ombor = {"olma": 40, "nok": 0, "anor": 15, "uzum": 0}
# nol = []
# for nom, qoldiq in ombor.items():
#     if qoldiq == 0:
#         nol.append(nom)
# print(nol)  


# savat = {"choy": 2, "somsa": 3}
# jami = 0
# for taom, soni in savat.items():
#     jami += menu[taom] * soni
# print(jami) 


# matn = "assalom"
# sanoq = {}
# for h in matn:
#     sanoq[h] = sanoq.get(h, 0) + 1
# print(sanoq) 

# # 10. Saylov
# ovozlar = ["Ali", "Vali", "Ali", "Aziza", "Ali"]
# natija = {}
# for n in ovozlar:
#     natija[n] = natija.get(n, 0) + 1

# golib = None
# eng_kop = 0
# for nomzod, soni in natija.items():
#     if soni > eng_kop:
#         eng_kop = soni
#         golib = nomzod
# print(f"{golib} ({eng_kop} ovoz)") 