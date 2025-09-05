import random
print("Hejsan svenjsan")
s1v = 0
s2v = 0
s1 = input("Vad är ditt namn spelare 1?")
s2 = input("Vad är ditt namn spelare 2?")
spela = True
while spela==True:
    s1s = random.randint(1, 6)
    print(s1,"rullade",s1s)
    s2s = random.randint(1, 6)
    print(s2,"rullade",s2s)
    if s1s>s2s:
        print(s1,"Är vinnaren")
        s1v+=1
    if s1s<s2s:
        print(s2,"Är vinnaren")
        s2v+=1
    if s1s==s2s:
        print("Oavgjort")
    if s1v == 2 or s2v == 2:
        print(s1,"har",s1v,"poäng")
        print(s2,"har",s2v,"poäng")
        spela = False
