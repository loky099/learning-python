students = {               #si usa per fare il "dictonary"
    "Gon" : "Enhancer" ,      #a Gon viene assegnato Enhancer, a Killuua Transmuter ecc
    "Killuua" : "Transmuter", 
    "Kurapika" : "Conjurer",      
    "Leorio" : "Emitter"
    }      

#print(students["Gon"]) #Output = Valore assegnato a Gon

for s  in students : 
    print (s, students[s],sep=",") #s sta per ogni elemento della lista -> lo stampa. dopo stampa il valore assegnato a s, con students[s]  (es. s[0] = Gon , students[s] = Enhancer ; s3 = Leorio , students[s] = Emitter)

            #sep= "," al print mette una virgola tra s e students[s] (prova a toglierlo per vedere la differenza nell'output)
