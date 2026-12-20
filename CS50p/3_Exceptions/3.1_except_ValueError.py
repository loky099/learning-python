try:                                     #we are telling the program to try to run the code below, if it fails, it will go to the except block
    x = int(input("What's x? "))
except ValueError:                                   #if the code in the try block fails, it will go to this except block and run the code below
    print("x is not an integer")
else:                                                    #if the code in the try block runs successfully, it will go to this else block and run the code below
    print(f"x is {x}")



#every point (3.2, 3.3) is the continuation of the previous point 