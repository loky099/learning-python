


name = input("what is your name? ").strip().title()    #strip rimuov gli spazi
                                                      #tile mette la prima lettera e le altre maiuscole    (nome e cognome f)
first, last = name.split(" ")          #split divide il valore in due variabili 

print("hello,", first, last)                #dopo "," (name) mette automaticamente un spazio tra hello e il nome inserito

#print("hello, " + name)               #funzione uguale, però devi aggiungere lo spazio   





print("hello,",last, sep="...")        #sep, tramite "," mette ...  

print("hello", last, end="=")          #end, mette 0 alla fine della frase e prende il prossimo imput e lo mette nella stessa riga   
print("ciao")





print(f"hello, {first}")                #f-string, all'inizio, permette di inserire variabili all'interno della strina, senza usare + o ,


print(f"hello,{last.strip().upper()}")