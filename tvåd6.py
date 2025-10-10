import random
spela=True
while spela==True:
    chargem=int(input('Hur många chargetärningar har du?'))
    if chargem==1:
        charged6=random.randint(1,6)
    elif chargem==2:
        charged6=random.randint(1,6)+random.randint(1,6)
    elif chargem==3:
        charged6=random.randint(1,6)+random.randint(1,6)+random.randint(1,6)
    else:
        print('Sluta Ljug')
        charged6=0
        
    skaha=random.randint(3,12)
    if charged6>=skaha:
        print('[Good boy, du klara chargen]')
    elif charged6!=0:
        print('[Du suger dingus]')
    if charged6!=0:
        print('Fick[',charged6,'] Behövde[',skaha,']')
    igen=str(input('Vill du testa igen? [j/n]'))
    if igen == 'nej':
        spela=False



