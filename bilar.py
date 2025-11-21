n = int(input("Hur många bilar? "))
m = int(input("Hur många däck? "))
b = m//4
if b >= n:
    print("Du har däck till alla bilar!")
else:
    print("Du har bara däck till", b, "bilar.")