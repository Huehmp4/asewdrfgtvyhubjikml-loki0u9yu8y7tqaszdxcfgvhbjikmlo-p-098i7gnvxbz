#logowani itd
import random
import json
def loading():
    with open("dane.json", "r", encoding="utf-8") as f:
        return json.load(f)
def saving(dane):
    with open("dane.json", "w", encoding="utf-8") as f:
        json.dump(dane, f, indent=4, ensure_ascii=False)

def log():
    dane = loading()
    nid = dane["next_id"]
    print('wpisz nazwe uzytkownika')
    nazwa = str(input())
    print('wpisz nazwisko uzytkownika')
    nazwisko = str(input())
    while True:
        try:
            x2 = int(input("admin? 1 tak lub 2 nie: "))
            if x2 == 1:
                admin = True
                agv = 5
            elif x2 == 2:
                admin = False
                agv = 0
                break
            else:
                print("Zla wartosc wpisz 1 albo 2, to ni jest takie chyba trudne")
                
        except ValueError:
            print("To nie jest liczba deklu")
    print('wpisz nowe haslo')
    x15 = int(input())
    while True:
        try:
            haslo = x15
            break
        except ValueError:
            print('jak zes wogule wpisal to skoro to jest int input?')
    dane["users"][str(nid)] = {
        "imie": nazwa,
        "nazwisko": nazwisko,
        "admin": admin,
        "haslo": haslo,
        "need": agv
    }
    dane["next_id"] = nid + 1
    print(f'twoje id to {nid}, przyda ci sie do logowania sie')
    print('jak na razie ni masz uprawnien poczekaj az admin ci zmieni na stosowne uprawnienia')
    saving(dane)
def login():
    dane = loading()
    print('podaj id')
    uid = str(input())
    if uid not in dane["users"]:
        print('ni ma takiego uzytkownika')
        return None
    print('podaj haslo')
    lol = int(input())
    if lol == dane["users"][uid]["haslo"]:
        print('zalogowano')
        return uid
    else:
        print('ni zalogowano')
        return None
def modif():
    dane = loading()
    print('wpisz id uzytkownika do edytowania')
    uid = str(input())
    if uid not in dane["users"]:
        print('ni ma takiego uzytkownika')
    else:
        print('podaj nowe imie')
        nazwa = str(input())
        print('podaj nowe nazwisko')
        nazwisko = str(input())
        print('podaj nowe haslo')
        haslo = int(input())
        print('podaj nowy poziom uprawnien')
        agv = int(input())
        if agv >= 5:
            agv = 4
            print('bobek ni jest admin i nigdy nie bedzie')
        
        dane["users"][uid]["imie"] = nazwa
        dane["users"][uid]["nazwisko"] = nazwisko
        dane["users"][uid]["haslo"] = haslo
        dane["users"][uid]["need"] = agv
        
        saving(dane)
        print("Zmieniono dane")