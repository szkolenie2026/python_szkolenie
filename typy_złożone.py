# listy
owoce = ["jabłko", "banan", "wiśnia", "banan"]
# dozw. duplikaty

print(owoce[1])
print(owoce[1:])
#lista jest zmienialna, dlatego fun. ktore uruchamiamy do nieczego nie przypisaujemy.
owoce.sort()

owoce.append(["a", "b"]) #lista w liscie
owoce.extend(["a", "b"]) #lista płaska

print(    owoce   )


owoce = [
          ["jabłko", "banan", "wiśnia", "banan"],
          ["jabłko", "banan", "wiśnia", "zczxc","abc"] ,
]
el = owoce[1][3] #[]wiersz        [w][k] kolumna
print (el)
print(owoce[1])

owoce[0][2] = "kiwi"

len(owoce[1])


tekst_CSV = "03/22/2025 jan KOWalski wypłata PLN: 8359"
moja_lista = tekst_CSV.split(" ")
print(moja_lista)
# ['03/22/2025', 'jan', 'KOWalski', 'wypłata', 'PLN:', '8359']
moja_lista.append(   moja_lista[1] + " " + moja_lista[2]   )
moja_lista.pop(1)
moja_lista.pop(1)
#alternatywa
# del moja_lista[2:4]

print(moja_lista)

#['03/22/2025', 'wypłata', 'PLN:', '8359', 'jan KOWalski']
#skoryguj znaki w im i nazwisku
moja_lista[4] = moja_lista[4].title()
#################################################################
print("*" * 60)
#krotki - tuple

#################################################################
#zestawy, zbiory


#################################################################
#słowniki - dict


dict = { "brand": "Ford",
         "model": "Mondeo",
         "year": 2018,
         10: "abc",
         (1,5): "parametry",
         "wlasciwosci": ["skora", "klima"]
         }
print(dict)
print(  dict["wlasciwosci"][1]  )