# # Masala 1: 1 dan 10 gacha sonlarni chiqarish
# print("1 dan 10 gacha sonlar:")
# for i in range(1, 11):
#     print(i)

# # Masala 2: Listdagi barcha ismlarni chiqarish
# ismlar = ["Ali", "Vali", "Hasan", "Malika", "Zuhra"]
# print("Do'stlarim:")
# for ism in ismlar:
#     print(f"Salom, {ism}!")

# # Masala 3: 1 dan 100 gacha juft sonlarni topish
# print("1 dan 100 gacha juft sonlar:")
# for son in range(2, 101, 2):
#     print(son, end=" ")

# # Masala 4: Sonlar yig'indisini hisoblash
# yigindi = 0
# for son in range(1, 51):
#     yigindi += son
# print("1 + 2 + 3 + ... + 50 = ", yigindi)

# # Masala 5: Matnning uzunligini topish
# a = input("Matn kiriting: ")
# uzunlik = 0
# for belgi in a:
#     uzunlik += 1
# print("Matn uzunligi:", uzunlik, "belgi")

# # Masala 6: 1–50 oralig'idagi 3 ga bo'linadigan sonlar
# print("1 dan 50 gacha bo'lgan 3 ga bo'linadigan sonlar:")
# count = 0
# for son in range(1, 51):
#     if son % 3 == 0:
#         print(son, end=" ")
#         count += 1
# print()  # yangi qator
# print("Jami:", count, "ta son")
# # ...existing code...

# # Masala 7: Matndan unli harflar sonini topish
# matn = input("Matn kiriting: ")
# unli_harflar = "aeiouAEIOU"
# soni = 0
# for belgi in matn:
#     if belgi in unli_harflar:
#         soni += 1
# print("Unli harflar soni:", soni)

# # Masala 8: Listdagi eng katta sonni topish
# sonlar = [23, 67, 12, 89, 45, 34, 91, 56, 78]
# eng_katta = sonlar[0]
# for son in sonlar:
#     if son > eng_katta:
#         eng_katta = son
# print("Eng katta son:", eng_katta)

# # Masala 9: Sonning raqamlari yig'indisi
# son = int(input("Son kiriting: "))
# raqamlar_yigindisi = 0
# for raqam in str(son):
#     raqamlar_yigindisi += int(raqam)
# print("Raqamlar yig'indisi:", raqamlar_yigindisi)

# # Masala 10: Faktorial hisoblash
# son = int(input("Musbat butun son kiriting: "))
# faktorial = 1
# for i in range(1, son + 1):
#     faktorial *= i
# print(f"{son}! = {faktorial}")

# # Masala 11: Multiplikatsiya jadvali (1–10)
# print("Multiplikatsiya jadvali (1–10):")
# for i in range(1, 11):
#     for j in range(1, 11):
#         print(f"{i} x {j} = {i * j}")
#     print()

# # Masala 12: Yulduzchalar bilan piramida
# print("Yulduzchalar bilan piramida:")
# balandlik = int(input("Piramida balandligini kiriting: "))
# for i in range(1, balandlik + 1):
#     print(" " * (balandlik - i) + "*" * (2 * i - 1))

# # Masala 13: Fibonachchining dastlabki 10 ta soni
# print("Fibonachchining dastlabki 10 ta soni:")
# a, b = 0, 1
# for _ in range(10):
#     print(a, end=" ")
#     a, b = b, a + b
# print()

# # Masala 14: Tub sonlarni topish
# print("1 dan 100 gacha bo'lgan tub sonlar:")
# for son in range(2, 101):
#     tub = True
#     for i in range(2, int(son**0.5) + 1):
#         if son % i == 0:
#             tub = False
#             break
#     if tub:
#         print(son, end=" ")
# print()

# # Masala 15: Raqamli soat simulyatori
# print("Raqamli soat simulyatori:")
# for soat in range(0, 24):
#     for minut in range(0, 60):
#         for sekund in range(0, 60):
#             print(f"{soat:02}:{minut:02}:{sekund:02}")