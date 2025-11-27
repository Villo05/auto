from Auto import Auto

auto_lista=[]

def beolvasas():
    b = open("auto.txt", "r", encoding="UTF-8")
    b.readline()
    sorok_lista=b.readlines()
    print(sorok_lista)
    print(type(sorok_lista))
    b.close()

    i=0
    while i<len(sorok_lista):
        sor=sorok_lista[i].strip().split("$")
        auto=Auto(sor[0],sor[1],int(sor[2]),sor[3])
        auto_lista.append(auto)
        i+=1

def flotta(auto_lista):
    szam=Auto("auto.txt")
