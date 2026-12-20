def main() : 
    hello("world")
    goodbye("world")



def hello(name):
    print (f"Hello, {name}")


def goodbye(name):
    print(f"Goodbye, {name}")


main()

if __name__ == "__main__":                  #only in this way you can use the function main(),    to put it into another file, like 4.8_say.py

    main()


#connected to 4.8_say.py