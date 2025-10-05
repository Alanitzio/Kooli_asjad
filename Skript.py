import random                       #Impordib mooduli juhuslike arvude genereerimiseks
from datetime import datetime       #Impordib mooduli kuupäeva ja kellaaja
import os                           #Impordib mooduli failiteede kontrollimiseks

file_path = 'andmed.txt'                                      # Failinimi, kuhu andmed kirjutatakse ja kust neid loetakse
current_time = datetime.now().strftime('%d.-%m.-%Y %H:%M:%S') # Võtab hetkeaja ja vormindab selle stringiks

def calculate_stats():
    total = 0                       # aktiveerib summa (total) muutuja
    counter = 0                     # aktiverib loenduri (count)
    for number in numbers:          # otsib läbi terve listi 
        total += number             # Liidab praeguse arvu summale
        counter += 1                # Suurendab loendurit (counter)
        average = total / counter   # Arvutab keskmise seni kogutud andmete põhjal
        maximum = max(numbers)      # Leiab suurima arvu listist

    print(f'Summa: {total}')            # Näitab arvude summat
    print(f'Keskmine: {average:.2f}')   # näitab lõpliku keskmise, ümardatuna 2 kohani
    print(f'Suurim arv: {maximum}')     # näitab suurima arvu
"""genererib 20 juhuslikku täisarvu vahemikus 1-100.()"""

print("Siin on minu tulemus: ")
with open(file_path, 'w', encoding='utf-8') as dest:        # Avab faili andmed.txt kirjutamiseks
    dest.write("Kuupäev: " + str(current_time) + '\n')      # Kirjutab faili kuupäeva ja rea vahetuse
    for n in range(20):                                     # Tsükkel, mis töötab 20 korda ehk tegin "Loopi"
        dest.write(str(random.randint(1,100)) + ' ')        # Genereerib arvu (1-100) muudab stringiks ja kirjtab faili lisades tühiku

numbers = []        #Loob tühja listi arvude hoidmiseks
if os.path.exists(file_path):                               # kontrollib, kas selline fail on olemas enne, kui seda avatakse
    with open(file_path, 'r', encoding='utf-8') as file:    # avab faili lugemiseks ('r')
        all_lines = file.readlines()                        # loeb faili infot listina
        numbers_line = all_lines[1].strip().split(' ') 
        for x in numbers_line:                              # Käib läbi stringidest koosneva listi
            if x:                                           # vaatab, kas element ei ole tühi String
                numbers.append(int(x))                      # lisab listi elemendi täisarvuna

else:
    print(f"Faili ei olnud olemas: {file_path}") 

print(f'Failist loetud arvud: {numbers}')                   #printib Terminalis failist sisse loetud täisarvude listi
if numbers:                                                 #uurib, kas numbrite list ei ole tühi
    calculate_stats()
else:
    print("Arvutamiseks pole numbreid.")                    #tuleb Error teave, kui arvud puuduvad