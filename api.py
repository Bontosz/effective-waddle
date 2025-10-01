import os
import requests

#tutaj wysyla api requesta o liste dostepnych walut
def Lista():
    url_Cur = "https://api.frankfurter.app/currencies"
    api_Cur = requests.get(url_Cur)
    dane_Cur = api_Cur.json()
    for klucz_Cur, wynik_Cur in dane_Cur.items():
        print (klucz_Cur, wynik_Cur)

#tutaj tutaj api przelicza
def Przeliczanie(ilosc, zCzego, naCo):
    url = "https://api.frankfurter.app/latest?amount={ilosc1}&from={z}&to={na}".format(ilosc1 = ilosc, z = zCzego, na = naCo)
    dane = requests.get(url).json()
    return dane['rates'][naCo]

#tutaj pyta czy osobo chce liste
pytanie = input("chcesz liste dostepnych walut (T/N): ").upper()
if pytanie == 'T':
    Lista()
    input("Naciśnij Enter, aby kontynuować...")
    os.system('cls')

#pyta o jaka walute do przeliczenia
zCzego = input("z jakiej waluty przliczyc: ").upper()
#pyta na jaka walute chce uzytkownik przeliczyc 
naCo = input("na jaka walute chcesz przeliczyc: ").upper()
os.system('cls')
#tutaj pyta o ilosc
ilosc = float(input("podaj ilosc waluty: "))
os.system('cls')

#tutaj wyswietla wynik
wynik = Przeliczanie(ilosc, zCzego, naCo)
print(wynik)

