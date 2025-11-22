# # Masala 1: 1 dan 10 gacha sonlarni chiqarish
# print("1 dan 10 gacha sonlar:")
# for son in range(1, 11):
#     print(son, end=" ")
# print()

# # Masala 2: Matndagi harflarni chiqarish
# matn = "Python"
# print("Matndagi harflar:")
# for harf in matn:
#     print("-" + harf)
# print()

# # Masala 3: Listdagi ismlarni chiqarish
# ismlar = ["Ali", "Vali", "Dilnoza", "Madina", "Sobir"]
# for ism in ismlar:
#     print(ism)

# # Masala 4: Juft sonlarni topish
# for son in range(2, 21):
#     if son % 2 == 0:
#         print(son, end=" ")
# print()

# # Masala 5: 1 dan n gacha sonlar yig'indisi
# n = int(input("Son kiriting: "))
# yigindi = 0
# for son in range(1, n + 1):
#     yigindi += son
# print("Yig'indi:", yigindi)

# # Masala 6: 1-100 oralig'ida 3 ga bo'linadigan sonlar
# print("1 dan 100 gacha bo'lgan 3 ga bo'linadigan sonlar:")
# count = 0
# for son in range(1, 101):
#     if son % 3 == 0:
#         print(son, end=" ")
#         count += 1
# print("\nJami 3 ga bo'linadigan sonlar soni:", count)

# # Masala 7: Unli harflarni sanash
# matn = input("Matn kiriting: ")
# unli_harflar = "aeiouAEIOU"
# soni = 0
# for belgi in matn:
#     if belgi in unli_harflar:
#         soni += 1
# print("Unli harflar soni:", soni)

# # Masala 8: Eng katta elementni topish
# sonlar = [45, 12, 89, 34, 67, 23, 91, 56, 78]
# eng_katta = sonlar[0]
# for son in sonlar:
#     if son > eng_katta:
#         eng_katta = son
# print("Eng katta son:", eng_katta)

# # Masala 9: Yig'indi, maksimum, minimum
# sonlar = [34, 12, 89, 5, 67, 23, 91, 45]
# raqamlar_yigindisi = 0
# maksimum = -float('inf')
# minimum = float('inf')
# for raqam in sonlar:
#     raqamlar_yigindisi += raqam
#     if raqam > maksimum:
#         maksimum = raqam
#     if raqam < minimum:
#         minimum = raqam
# ortalama = raqamlar_yigindisi / len(sonlar)
# print("Sonlar:", sonlar)
# print("Yig'indi:", raqamlar_yigindisi)
# print("Maksimum:", maksimum)
# print("Minimum:", minimum)
# print("O'rtacha:", ortalama)

# # Masala 10: Matnni teskari o'qish
# matn = "Python"
# teskari_matn = ""
# for belgi in matn:
#     teskari_matn = belgi + teskari_matn
# print("Asl matn:", matn)
# print("Teskari matn:", teskari_matn)

# # Masala 11: Multiplikatsiya jadvali 1-10
# print("Multiplikatsiya jadvali (1–10):")
# for i in range(1, 11):
#     for j in range(1, 11):
#         print(f"{i*j:4}", end=" ")
#     print()  # yangi qator

# # Masala 12: Yulduzcha piramida
# balandlik = int(input("Piramida balandligini kiriting: "))
# for i in range(1, balandlik + 1):
#     print(" " * (balandlik - i) + "*" * (2 * i - 1))

# # Masala 13: Fibonachchi 10 ta son
# print("Fibonachchining dastlabki 10 ta soni:")
# a, b = 0, 1
# for _ in range(10):
#     print(a, end=" ")
#     a, b = b, a + b
# print()

# # Masala 14: So'zlar sonini topish
# gap = "Python dasturlash tili juda qiziqarli va kuchli"
# sozlar = gap.split()
# soni = 0
# for so_z in sozlar:
#     soni += 1
# print("So'zlar soni:", soni)

# # Masala 15: Murakkab naqsh
# balandlik = int(input("Naqsh balandligini kiriting: "))
# for i in range(1, balandlik + 1):
#     for j in range(1, i + 1):
#         print("*", end=" ")
#     print()

