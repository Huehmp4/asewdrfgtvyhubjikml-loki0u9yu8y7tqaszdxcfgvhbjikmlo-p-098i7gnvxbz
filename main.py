import json
import funkcje1 as d
import funkcje2 as p
import inne as e
lagged = False
print('cos tam niewiem xD')
while True:
    if lagged == False:
        print('ni jestes zalogowany co robisz? 1 - logujesz sie 2 - tworzysz uzytkownika 3 - patrzysz podstawowe info')
        m2 = int(input())
        while True:
            try:
                if m2 == 1:
                    zuid = d.login()
                    if zuid is not None:
                        lagged = True
                        break
                elif m2 == 2:
                    d.log()
                    break
                elif m2 == 3:
                    kebab = d.loading()
                    print(f'{kebab["firma"]}')
                    break
                else:
                    print("Zla wartosc wpisz 1, 2 albo 3, to ni jest takie chyba trudne")                 
            except ValueError:
                print("To nie jest liczba deklu")
    elif lagged == True:
        gf = d.loading()
        usd = gf["users"][zuid]
        uprawnienia = p.permgiv(usd["need"])
        
        print('co robisz?')
        print('1 - patrzysz co masz na zapleczu i ile masz kasy') #zrobione
        print('2 - kupujesz') #zrobione
        print('3 - sprzedajesz') #zrobione
        print('4 - zmieniasz dane uzytkownikow') #zrobione
        print("5 - raport stanu firmy")
        
        wybor = int(input())
        
        if wybor == 1:
            if hasattr(uprawnienia, 'przegladaj_firme'):
                p.Uprawnienia0.przegladaj_firme(gf["firma"])
            else:
                print("Brak uprawnien")
        elif wybor == 2:
            print('co chcesz kupic?')
            print('1 - kebaby')
            print('2 - wodki')
            print('3 - czarnych ludzi')
            print('4 - BEZSZCZOTKOWA SZLIFIERKA AKUMULATOROWA KĄTOWA KĄTÓWKA DIAX 2xAKU 3AH TARCZE')
            wybor2 = int(input())
            if wybor2 == 1:
                if hasattr(uprawnienia, 'handluj_przedmiot1'):
                    p.Uprawnienia1.handluj_przedmiot1(gf["produkty"])
                else:
                    print("Brak uprawnien xD")
            elif wybor2 == 2:
                if hasattr(uprawnienia, 'handluj_przedmiot2'):
                    p.Uprawnienia2.handluj_przedmiot2()
                else:
                    print("Brak uprawnien xD")
            elif wybor2 == 3:
                if hasattr(uprawnienia, 'handluj_przedmiot3'):
                    p.Uprawnienia3.handluj_przedmiot3()
                else:
                    print("Brak uprawnien xD")
            elif wybor2 == 4:
                if hasattr(uprawnienia, 'handluj_przedmiot4'):
                    p.Uprawnienia4.handluj_przedmiot4()
                else:
                    print("Brak uprawnien xD")
        elif wybor == 3:
            print('co chcesz sprzedac?')
            print('1 - kebaby')
            print('2 - wodki')
            print('3 - czarnych ludzi')
            print('4 - BEZSZCZOTKOWA SZLIFIERKA AKUMULATOROWA KĄTOWA KĄTÓWKA DIAX 2xAKU 3AH TARCZE')
            wybor2 = int(input())
            if wybor2 == 1:
                if hasattr(uprawnienia, 'handluj_przedmiot1'):
                    p.Uprawnienia1.sprz_przd1(gf["produkty"])
                else:
                    print("Brak uprawnien xD")
            elif wybor2 == 2:
                if hasattr(uprawnienia, 'handluj_przedmiot2'):
                    p.Uprawnienia2.sprz_przd2(gf["produkty"])
                else:
                    print("Brak uprawnien xD")
            elif wybor2 == 3:
                if hasattr(uprawnienia, 'handluj_przedmiot3'):
                    p.Uprawnienia3.sprz_przd3(gf["produkty"])
                else:
                    print("Brak uprawnien xD")
            elif wybor2 == 4:
                if hasattr(uprawnienia, 'handluj_przedmiot4'):
                    p.Uprawnienia4.sprz_przd4(gf["produkty"])
                else:
                    print("Brak uprawnien xD")          
        elif wybor == 4:
            if hasattr(uprawnienia, 'zmien_dane_uzytkownika'):

                print(f"masz tu uzytkownikow:  {gf["users"]}")
                d.modif()
            else:
                print("Brak uprawnien")
        elif wybor == 5:
            if hasattr(uprawnienia, 'zmien_dane_uzytkownika'):
                e.tw_rp()
                print('plik gdzies byl stworzony, poszukaj se go sam xD')
            else:
                print("Brak uprawnien")