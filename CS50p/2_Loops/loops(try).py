while True: 
    x = int(input("What is x? "))
    if x <= 0 :
        continue                          # dice di continuare il loop delle prime 2 righe  (9 , 10 )
    else:
        break


for _ in range(x):                       #in genere _ si usa per loops che non si useranno dopo nel codice
    print  ("meow")