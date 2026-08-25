#uprawnienia
import json
import funkcje1 as d
import random
class Uprawnienia0:

    def przegladaj_firme(self):
        kebabe = d.loading()
        print(f'{kebabe["firma"]}')


class Uprawnienia1(Uprawnienia0):


    def handluj_przedmiot1(self):
        lolcat = d.loading()
        porno = lolcat["produkty"]["pr1"]["cp"]
        porno += random.randint(-10,10)
        porno = max(1, porno)
        print(f'ile chcesz kupic kebabow za {porno}, cena podstawowa to {lolcat["produkty"]["pr1"]["cp"]}?')
        try:
            x2 = int(input())
            x5 = x2 * porno
            lolcat["firma"]["kasa"] -= x5
            lolcat["firma"]["kebaby"] += x2
            if lolcat["firma"]["kasa"] <= 0:
                print('ale z ciebie pracownik, zbankrutowales firme')
                exit()
            else:
                d.saving(lolcat)
                print('zakup teoretycznie udany')
        except ValueError: 
            print('trudno wyklikac cyfre?')

    def sprz_przd1(self):
        lolcat = d.loading()
        porno = lolcat["produkty"]["pr1"]["cp"]
        porno += random.randint(-10,10)
        porno = max(1, porno)
        print(f'ile chcesz sprzedac kebabow za {porno}, cena podstawowa to {lolcat["produkty"]["pr1"]["cp"]}?')
        print(f'masz tego {lolcat["firma"]["kebaby"]}')
        try:
            x2 = int(input())
            x5 = x2 * porno
            lolcat["firma"]["kasa"] += x5
            lolcat["firma"]["kebaby"] -= x2
            if lolcat["firma"]["kasa"] <= 0:
                print('ale z ciebie pracownik, zbankrutowales firme')
                exit()
            else:
                print('sprzedarz teoretycznie udana')
                print(f'firma ma teraz{lolcat["firma"]["kasa"]} kasy')
                d.saving(lolcat)
        except ValueError: 
            print('trudno wyklikac cyfre?')
class Uprawnienia2(Uprawnienia1):


    def handluj_przedmiot2(self):
        lolcat = d.loading()
        porno = lolcat["produkty"]["pr2"]["cp"]
        porno += random.randint(-10,10)
        porno = max(1, porno)
        print(f'ile chcesz kupic wodek za {porno}, cena podstawowa to {lolcat["produkty"]["pr2"]["cp"]}?')
        try:
            x2 = int(input())
            x5 = x2 * porno
            lolcat["firma"]["kasa"] -= x5
            lolcat["firma"]["wodki"] += x2
            if lolcat["firma"]["kasa"] <= 0:
                print('ale z ciebie pracownik, zbankrutowales firme')
                exit()
            else:
                d.saving(lolcat)
                print('zakup teoretycznie udany')
        except ValueError: 
            print('trudno wyklikac cyfre?')

    def sprz_przd2(self):
        lolcat = d.loading()
        porno = lolcat["produkty"]["pr2"]["cp"]
        porno += random.randint(-10,10)
        porno = max(1, porno)
        print(f'ile chcesz sprzedac wodek za {porno}, cena podstawowa to {lolcat["produkty"]["pr1"]["cp"]}?')
        print(f'masz tego {lolcat["firma"]["wodki"]}')
        try:
            x2 = int(input())
            x5 = x2 * porno
            lolcat["firma"]["kasa"] += x5
            lolcat["firma"]["wodki"] -= x2
            if lolcat["firma"]["kasa"] <= 0:
                print('ale z ciebie pracownik, zbankrutowales firme')
                exit()
            else:
                print('sprzedarz teoretycznie udana')
                print(f'firma ma teraz{lolcat["firma"]["kasa"]} kasy')
                d.saving(lolcat)
        except ValueError: 
            print('trudno wyklikac cyfre?')
class Uprawnienia3(Uprawnienia2):


    def handluj_przedmiot3(self):
        lolcat = d.loading()
        porno = lolcat["produkty"]["pr3"]["cp"]
        porno += random.randint(-10,10)
        porno = max(1, porno)
        print(f'ile chcesz kupic czarnych ludzi za {porno}, cena podstawowa to {lolcat["produkty"]["pr3"]["cp"]}?')
        try:
            x2 = int(input())
            x5 = x2 * porno
            lolcat["firma"]["kasa"] -= x5
            lolcat["firma"]["czarni ludzie"] += x2
            if lolcat["firma"]["kasa"] <= 0:
                print('ale z ciebie pracownik, zbankrutowales firme')
                exit()
            else:
                d.saving(lolcat)
                print('zakup teoretycznie udany')
        except ValueError: 
            print('trudno wyklikac cyfre?')

    def sprz_przd3(self):
        lolcat = d.loading()
        porno = lolcat["produkty"]["pr3"]["cp"]
        porno += random.randint(-10,10)
        porno = max(1, porno)
        print(f'ile chcesz sprzedac czarnych ludzi za {porno}, cena podstawowa to {lolcat["produkty"]["pr1"]["cp"]}?')
        print(f'masz tego {lolcat["firma"]["czarni ludzie"]}')
        try:
            x2 = int(input())
            x5 = x2 * porno
            lolcat["firma"]["kasa"] += x5
            lolcat["firma"]["czarni ludzie"] -= x2
            if lolcat["firma"]["kasa"] <= 0:
                print('ale z ciebie pracownik, zbankrutowales firme')
                exit()
            else:
                print('sprzedarz teoretycznie udana')
                print(f'firma ma teraz{lolcat["firma"]["kasa"]} kasy')
                d.saving(lolcat)
        except ValueError: 
            print('trudno wyklikac cyfre?')
class Uprawnienia4(Uprawnienia3):


    def handluj_przedmiot4(self):
        lolcat = d.loading()
        porno = lolcat["produkty"]["pr4"]["cp"]
        porno += random.randint(-10,10)
        porno = max(1, porno)
        print(f'ile chcesz kupic BEZSZCZOTKOWA SZLIFIERKA AKUMULATOROWA KĄTOWA KĄTÓWKA DIAX 2xAKU 3AH TARCZE za {porno}, cena podstawowa to {lolcat["produkty"]["pr4"]["cp"]}?')
        try:
            x2 = int(input())
            x5 = x2 * porno
            lolcat["firma"]["kasa"] -= x5
            lolcat["firma"]["BEZSZCZOTKOWA SZLIFIERKA AKUMULATOROWA KĄTOWA KĄTÓWKA DIAX 2xAKU 3AH TARCZE"] += x2
            if lolcat["firma"]["kasa"] <= 0:
                print('ale z ciebie pracownik, zbankrutowales firme')
                exit()
            else:
                d.saving(lolcat)
                print('zakup teoretycznie udany')
        except ValueError: 
            print('trudno wyklikac cyfre?')

    def sprz_przd4(self):
        lolcat = d.loading()
        porno = lolcat["produkty"]["pr4"]["cp"]
        porno += random.randint(-10,10)
        porno = max(1, porno)
        print(f'ile chcesz sprzedac BEZSZCZOTKOWA SZLIFIERKA AKUMULATOROWA KĄTOWA KĄTÓWKA DIAX 2xAKU 3AH TARCZE za {porno}, cena podstawowa to {lolcat["produkty"]["pr1"]["cp"]}?')
        print(f'masz tego {lolcat["firma"]["BEZSZCZOTKOWA SZLIFIERKA AKUMULATOROWA KĄTOWA KĄTÓWKA DIAX 2xAKU 3AH TARCZE"]}')
        try:
            x2 = int(input())
            x5 = x2 * porno
            lolcat["firma"]["kasa"] += x5
            lolcat["firma"]["BEZSZCZOTKOWA SZLIFIERKA AKUMULATOROWA KĄTOWA KĄTÓWKA DIAX 2xAKU 3AH TARCZE"] -= x2
            if lolcat["firma"]["kasa"] <= 0:
                print('ale z ciebie pracownik, zbankrutowales firme')
                exit()
            else:
                print('sprzedarz teoretycznie udana')
                print(f'firma ma teraz{lolcat["firma"]["kasa"]} kasy')
                d.saving(lolcat)
        except ValueError: 
            print('trudno wyklikac cyfre?')
class Uprawnienia5(Uprawnienia4):


    def zmien_dane_uzytkownika(self, dane, uid, nowe_dane):
        dane["users"][uid].update(nowe_dane)
        print("Zmieniono dane uzytkownika")
def permgiv(poziom):
    mapa = {
        0: Uprawnienia0,
        1: Uprawnienia1,
        2: Uprawnienia2,
        3: Uprawnienia3,
        4: Uprawnienia4,
        5: Uprawnienia5
    }
    klasa = mapa[poziom]
    return klasa()