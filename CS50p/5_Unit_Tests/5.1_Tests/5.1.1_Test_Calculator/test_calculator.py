from Calculator import square

import pytest 

#use pytest to test the function, in the terminal

def test_positive(): 
    assert square(2) == 4
    assert square(3) == 9


def test_negative(): 
    assert square(-2) == 4
    assert square(-3) == 9  


def test_zero(): 
    assert square(0) == 0 

#tutto questo per testare la funzione square, per un numero (int) positivo, negativo o 0 

#però, nel caso ci siamo scordati di mettere int in "x = int(input("What's x? ")) " (guarda calculator.py)
#in questo caso se scriviamo una String, il test fallirà     

#allora facciciamo una funzione che testiamo se la funzione square ritorna un errore, se gli passiamo una stringa, e quindi non un int


def test_str(): 
    with pytest.raises(TypeError):
        square("cat")


