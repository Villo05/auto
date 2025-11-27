import random

def lotto_szamok():
    szamok=[]
    i=0
    print(f"Lottó számok: ",end="")
    while i<5:
        lotto=random.randint(1,90)
        szamok.append(lotto)
        if i==4:
            print(lotto,end=" ")
        else:
            print(lotto,end="; ")

        i+=1
    print("\n")
    return szamok

def egyjegyuek_szama(szamok):
    i=0
    egyjegyu=0
    for i in range(len(szamok)):
        if 0 <= szamok[i] <= 9:
            i+=1
            egyjegyu+=1
    print("Az egyjegyűek száma:", egyjegyu)
    return egyjegyu

def file_kiir(egyjegyu):
    print(egyjegyu)
    with open("szamok.txt", "w", encoding="utf-8") as sz:
        sz.write(f"Az egyjegyűek száma: { egyjegyu}")
    


    


