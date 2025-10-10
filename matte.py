import random
t=0
spela=True
ran=random.randint(1,1000000)
while spela==True:
    i=int(input('Gissa vilket nummer datorn har valt, Välj ett nummer 1-1000000: '))
    if i>ran:
        print('[För högt]') 
        t+=1
    elif i<ran:
        print('[För lågt]')
        t+=1
    else:
        print('[Du gissa rätt!!! XD]')
        t+=1
        spela=False
        if spela==False:
            print('[Det tog dig[',t,']försök]')
            om=input('Vill du spela igen [ja/nej]')
            if om=='ja':
                spela=True
                ran=random.randint(1,10)
                t=0
    
