names= []                                               #creiamo una lista vuota

for i in range(3) :                                     #ripetiamo 3 volte il ciclo for -> per chiedere 3 nomi
    names.append(input("What's your name? "))            #"apppend" serve per aggiungerre un elemento alla lista (name) 


for name in sorted(names) :                             #"sorted" crea una nuova lista, ordinata in ordine alfabetico, senza modificare la lista originale (names) 
      print(f"hello, {name}")                                  #invece "sort"  modifica la lista originale (names) 


#we need to save the information that the user has been inpoutting
# see: names_semplefied.py


