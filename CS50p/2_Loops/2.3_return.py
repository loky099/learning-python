def main():
    number = user_input()
    meow(number)

def user_input():
    while True:
        x = int(input("what is x? "))
        if x > 0:
            return x                           #se avessimo messo break il codice non avrebbe funzionato, con return abbiamo messo x fuori dalla funzione (def)

def meow(number):
    for _ in range(number):
        print("meow")