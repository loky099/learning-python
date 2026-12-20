name = input("What's your name? ")


file = open("3names.txt", "a")               #apre il file names.txt , "a" significa apppend -> aggiunge un nuovo name senza cancellare i precedenti
file.write(f"{name}\n")                               #scrive il name nel file e va a capo con \n   (ho usato le f-string!)      
file.close()                                                # chiude il file


#invece che scrivere open e close, possiamo fare in una altra maniera:
#with open("names.txt", "a") as file:                                       #con with open non serve chiudere il file, lo fa in automatico
#    file.write(f"{name}\n")

