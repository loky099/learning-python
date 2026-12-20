x = float(input("x= "))

y = int(input("y= "))

z = round(x / y , 3)                       #round arrotonda il numero,  la "," specifica per quanti numeri decimali voglio (qua per esempio 2,000)


print(z)  



#print(f"{z:,}")                           #come per print, questo è un f-string.   dopo z ho messo ": " e " ." per dire che voglio un numero intero ( 1000 = 1,000)

#print(f"{z:.2f}")                         #come sopra, ma con 2 numeri decimali (1000 = 1000.00).     (puoi anche combinare , e .)
                                            
     

            #___________ATTENZIONE, python usa il sistema americano per . e , __________