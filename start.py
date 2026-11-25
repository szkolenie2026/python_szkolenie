print("Cześć. Działamy")
# import cowsay
# cowsay.cow("Czesc")
# cowsay.dragon("Czesc")
# print(cowsay.char_names)
# CTRL /
print("tekst", "inny tekst")
print("tekst" + " inny tekst")  # konkatenacja tekstów &
print("*" * 60)

# zmienne
x = 5
y = 10
z = x + y
print(z)
x = "Ala ma kota"
# deklaracja
# definicja zmiennej
abc = None


x = "Ala ma kota"  # str
y = 12  # int
z = 12.43  # float
q = 0.3  # 30%
w = True  # bool

y = "10.44"
xx = round(float(y) + z, 2)
print(xx)

wakacje = "Łeba"
kiedy = 15
kasa = 176876876234.23452234
print("na wakacje pojadę ", kiedy, " do miasta ", wakacje)
# alternatywa - F - STRING
print(f" Na wakacje pojadę: {wakacje} do miasta: {kiedy} wydam: {kasa:_.2f} ")
ładna_liczba = f"{kasa:_.2f}".replace("_", " ")
print(f"Liczba: {ładna_liczba} ")

print(len(str(kasa)))


imie = "rafal"
# str są niezmienne, dltego trzeba przyg. kopię obiektu
# nową zmienną
poprawione_imie = imie.upper()

print(poprawione_imie)

imie = imie.title()
imie = imie.replace("l", "ł")
# łańcuch wywołań
imie = imie.title().replace("l", "ł").replace("ł", "xx")


print(imie)

from datetime import datetime, date, timedelta

print("*" * 60)
tekst_CSV = "03/22/2025 jan KOWalski wypłata PLN: 8359"
tekst_CSV = "03/22/2025 marek PiĘKNY wypłata PLN: 10992.12"
# IntelliSense - CTRL SPACJA
data = tekst_CSV[0:10]
data_prawidłowa = datetime.strptime(data, "%m/%d/%Y")

dzien = tekst_CSV[3:5]
mc = tekst_CSV[0:2]
rok = tekst_CSV[6:10]
wyplata = tekst_CSV.find(" wypłata")
osoba = tekst_CSV[11:wyplata].title()
pln = tekst_CSV.find("PLN:")
kasa = float(tekst_CSV[pln + 5 :]) / 4.33
print(f"{rok}-{mc}-{dzien} {osoba} {kasa:.2f}")
# 2025-03-22 Jan Kowalski 1930.48
# 2025-03-22 Marek Piękny 2538.60


print("*" * 60)

urodziny = date(1995, 10, 25)
print(f"Urodziny: {urodziny}")
