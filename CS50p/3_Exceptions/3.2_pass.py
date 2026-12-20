def main() : 
    x = get_int()
    print(f"x is {x}")

def get_int() : 

    while True : 
        try: 
            x = int(input("What's x? "))
            return x
        except ValueError: 
            pass                                #pass means do nothing, it will just go back to the top of the while loop and ask for input again
                                                #but it doesnt tell the user what is wrong 



main() 