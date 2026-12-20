Bleach=     [
    {"name": "Ichigo " , "type" : "Hybrid", "home" : "Karakura town" } , 
     {"name": "Yhwach" , "type" : "Quincy", "home" : None} ,                             #None = nulla in python   
    {"name": "Kyoraku" , "type" : "Shinigami", "home" : "Soul Society" } ,
    {"name" : "orihime" , "type" : "Human", "home" : "Karakura town" } ,
]   #same "name" but different variables 

for B in Bleach:   #B sta per ogni elemento della lista Bleach, quindi, B è un dizionario
    print(B["name"], B["type"], B["home"], sep=",")  #B sta per ogni elemento della lista, stampa il valore assegnato a name, type e home. sep= "," al print mette una virgola tra name, type e home (prova a toglierlo per vedere la differenza nell'output)