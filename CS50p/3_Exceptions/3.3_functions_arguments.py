def main(): 
    x = get_int("What is x? ")                                   #the condition in the get_int function is that it will only accept an integer input, if the user inputs a string or float, it will go to the except block and ask for input again                    
    print(f"x is {x}")


def get_int(prompt):                                                        #promp is the parameter that will be passed to the function when it is called in the main function (here : "What is x? ")
    while True: 
        try: 
            x = int(input(prompt))                                              #x= int(input("What is x?"))
            return x
        except ValueError: 
            pass  