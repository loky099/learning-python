name = input("whats your name? ")

match name : 
    case "Rukia" | "Byakuya" | "Renji" : 
        print("shinigami")
    case "Ulquiorra" | "Nnoitra" | "Nel" | "Haribel" :
        print("arrancar")
    case "Ichigo" | "Orihime" | "Uryu" :
        print("human")  

    case _ : 
        print("Who? ")