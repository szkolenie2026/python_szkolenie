# bloki warunkowe
kolor = "zielony"

if kolor == "biały":
    print("kupię")

elif kolor == "różowy":
    print("SUPER!")

#opcjonalnie
else:
    print("nie kupię")
print("test ")



if kolor == "zielony":
    print("jest zielony")
else:
    print("nie ma zielony")

temp = 25
if kolor == "czerwpony":
    print("jest czerwony")   
    if temp>30:
        print ("kupię")
    else:
        print("nie kupie")
          
print("*" * 60)
kolor = "zielony"
cena = 90000
#kupie w cenie do 65k, zielony, biały

if (kolor == "zielony" or \
    kolor == "biały") and \
    cena <= 65000:
    print("kupię")