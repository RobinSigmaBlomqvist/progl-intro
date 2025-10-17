import random
play=True
while play==True:
    dealer=random.randint(1,6)+random.randint(1,6)
    if dealer>11:
            dealer='Bust'
    while dealer <8 and dealer!='Bust':
        dealer+=random.randint(1,6)
    if dealer>11:
            dealer='Bust' 
    spela=True
    randhand=True
    w=0
    spel=str(input('Vill du gambla?[j/n]'))
    bet=int(input('Hur mycket vill du betta(sek)?'))
    if spel=='j':
        spela=True
    else:
        spela=False
    while randhand==True:
        sum=random.randint(1,6)+random.randint(1,6)
        randhand=False
    while spela==True:
        if sum==11:
            print('Du fick[11]:)')
            spela=False
        elif sum<11:
            print('Du har[',sum,']')
            hit=str(input('Hit?[j/n]'))
            if hit=='j':
                sum+=random.randint(1,6)
            else:
                spela=False
        else:
            print('Du gisk [Bust]')
            sum='Bust'
            spela=False
    print('Dealern fick[',dealer,']och du fick[',sum,']')
    if dealer=='Bust':
        if sum<=11:
            print('Du vann')
            w+=2
        else:
            print('Oavgjort')
            w+=1
    elif sum=='Bust':
        if dealer<=11:
            print('Du förlora dingus')
            w+=0
        else:
            print('Oavgjort')
            w+=1
    elif sum>dealer:
        print('Skibtastic du vann :b')
        w+=2
    elif sum==dealer:
        print:('Oavgjort')
        w+=1
    else:
        print('Du fuking suger balle >:(')
        w+=0
    if w==1:
        print('Du får tillbacks din bet')
    elif w==0:
        print('Du tappar allt')
    elif w==2 and sum==11:
        print('Du får tillbacka[',bet*2.5,']')
    else:
        print('Du får tilbacka[',bet*2,']')
    playa=str(input('Vill du gambla igen?'))
    if playa=='j':
        play=True
    else:
        play=False