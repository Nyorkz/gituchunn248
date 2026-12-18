# import datetime

# def taksi(km, tun = False):
#     narx = 6000 + 2500 * km  
#     if tun == True:
#         narx = narx + narx * 0.2 

#     return narx
# print(datetime.datetime.utcnow())

# print(taksi(4))
# print(taksi(10, True))

# def juftmi(n):
#     if n % 2 == 0:
#         return True
#     else:
#         return False

# for i in range(1, 11, 1):
#     print(i, juftmi(i))

# def maydon(a,b=None):
#     if b == None:
#         return a*a
#     else:
#         return a*b

# print(maydon(4))


# # Uy ishi

# def harf_soni(matn, harf):
#     soni = 0
#     for h in matn:
#         if h == harf:
#             soni += 1
#     return soni

# print(harf_soni("assalom", "s"))   


# def sum_rek(n):
#     if n == 1:
#         return 1
#     return n + sum_rek(n - 1)

# print(sum_rek(100))   



# def daraja(a, n):
#     if n == 0:
#         return 1
#     return a * daraja(a, n - 1)

# print(daraja(2, 10))   



# def polindrom(s):
#     return s == s[::-1]

# print(polindrom("qoq"))   

# kitob = {"Aziza": "901112233", "Ali": "935556677", "Bahodir": "977778899"}
# natija = sorted(kitob.items(), key=lambda p: len(p[0]))
# print(natija) 




