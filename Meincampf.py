import random

n = input ("Skriv in ditt namn: ")
pl = 100 #player life
zl = 100 #zombie life
spela = True
while spela==True:#Spelloopen
    pl -= random.randint(1, 10)#skada till player
    if pl <= 0:
        spela = False
    zl -= random.randint(1, 10)#skada till zombie
    if zl <= 0:
        spela = False
    print(n,"har[",pl,"HP] Zombie har[",zl,"HP]")#status
if spela == False:#Resultat av spelet
    if pl <= 0 and zl > 0:#Zombie vinner
        print("You died")#string
    if zl <= 0 and pl > 0:#Player vinner
        print(n,"har vunnit!")#string
    if pl <= 0 and zl <= 0:#Båda dör
        print("Båda dog")#string



