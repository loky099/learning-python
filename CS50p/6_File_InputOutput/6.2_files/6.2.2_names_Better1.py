with open ("names.txt" , "r" ) as file:                         #"r" significa read -> legge il file 
    lines = file.readlines()                                         #readlines() legge tutte le linee del file e le mette in una lista (lines)

for line in lines : 
    print (f"hello, {line.rstrip()}")                                         #rstrip() elimina gli spazi vuoti a destra e a sinistra della stringa (in questo caso il \n)


#però in questo caso se voglio che all'output si afatto un qualsiasi sorting o cambio del DATA devo fare..:
#guarda 6.2.3