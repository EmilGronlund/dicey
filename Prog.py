import random
print("Välkommen till rulla tärningsspelet!")
spelare1 = input("Spelare 1, vänligen skriv ditt namn: ")
print(f"Hej {spelare1}, nu är det dags att rulla tärning!")
spela = True
while spela == True:
    spelare1_vinster = 0
    spelare2_vinster = 0
    for i in range (3):
        spelare1_slag = random.randint(1, 6)
        spelare2_slag = random.randint(1, 6)
        if spelare1_slag > spelare2_slag:
            print(f"{spelare1} vinner denna runda.")
            spelare1_vinster += 1
        elif spelare2_slag > spelare1_slag:
            print("Spelare 2 vinner denna runda.")
            spelare2_vinster += 1
        else:
            print("Oavgjort, ingen vinner denna runda.")
    if spelare1_vinster > spelare2_vinster:
        print("Grattis! Du besegrade datorn.")
    elif spelare2_vinster > spelare1_vinster:
        print("Datorn besegrade dig.")
    else:
        print("Oavgjort, ingen vann spelet.")
    spela_igen = input("Vill du spela igen? (j/n): ")
    if spela_igen == "n":
        spela = False
