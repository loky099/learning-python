def main(): 
    name = input( " what is your name? ")
    hello(name)


def hello(to) : 
    print("hello, " + to)                           #se al posto di "to", metto "name" non funziona, perché name è una variabile locale della funzione "hello()"                       



main()                                              #serve per far partire la funzione "main()"



                      
                      #possiamo fare la stessa cosa anche con altre funzioni (es. int o float)