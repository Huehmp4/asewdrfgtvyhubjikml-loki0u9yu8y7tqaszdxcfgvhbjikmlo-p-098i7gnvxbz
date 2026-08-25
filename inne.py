import json
import funkcje1 as l

def tw_rp():
    borys = l.loading()
    file = open('raport.txt', 'w',  encoding="utf-8")

    file.write(f"stan firmy: {borys['firma']}\n")
    for id, users in borys["users"].items():
        file.write(f"ID: {id}, Imie: {users['imie']}, Nazwisko: {users['nazwisko']}\n")
    file.write(f" lacznie jest: {len(borys['users'])} pracownikow\n")
    file.close()