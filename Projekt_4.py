ukoly = []

def pridat_novy_ukol():
    while True:
        nazev_ukolu = input('Zadejte nazev ukolu: ').strip()
        popis_ukolu = input('Zadejte popis ukolu: ').strip()
        if nazev_ukolu and popis_ukolu:
            ukoly.append({'nazev': nazev_ukolu, 'popis': popis_ukolu})
            print('Byl pridan novy ukol:')
            print('Nazev ukolu:', nazev_ukolu)
            print('Popis ukolu:', popis_ukolu)
            print('-------------------------------\n')
            break
        else:
            print('Nazev i popis ukolu musi byt zadany. Zkuste to znovu.\n')

def zobrazit_vsechny_ukoly():
    print('Seznam ukolu:')
    if ukoly:
        for index, ukol in enumerate(ukoly, 1):
            print(f'{index}. {ukol["nazev"]} - {ukol["popis"]}')            
    else:
        print('Seznam ukolu je prazdny.')
    print('-------------------------------', '\n')

def odstranit_ukol():
    zobrazit_vsechny_ukoly()
    if not ukoly:
        return
                  
    try:
        cislo = int(input('Zadejte cislo ukolu, ktery chcete odstranit: '))
        if 1 <= cislo <= len(ukoly):
            smazany = ukoly.pop(cislo - 1)
            print(f'Ukol "{smazany["nazev"]}" byl odstranen.\n')
        else:
            print('Neplatne cislo ukolu.\n')
    except ValueError:
        print('Zadejte prosim platne cislo.\n')
        

def konec_programu():
    print('Program ukoncen.')
    exit()

def hlavni_menu():
    while True:
        print ('''Spravce ukolu - Hlavni menu:
1. Pridat novy ukol
2. Zobrazit vsechny ukolu
3. Odstranit ukol
4. Konec programu
Vyberte moznost (1-4)
-------------------------------               
               ''' )
        
        cislo = input()
        if cislo in ('1', '2', '3', '4'):
            if cislo == '1':
                pridat_novy_ukol()
            elif cislo == '2': 
                zobrazit_vsechny_ukoly()
            elif cislo == '3':
                odstranit_ukol()
            elif cislo == '4':
                konec_programu() 
                break          
        else:
            print('Zadana hodnota neni spravna. Zadejte novou hodnotu 1-4.')
            
hlavni_menu()