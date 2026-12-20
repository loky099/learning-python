from Hello import hello

def test_hello(): 
   # hello("David") == "hello, David"  wont work because hello prints instead of returning a value

    assert hello() == "hello, world"  # This will fail because hello prints instead of returning a value 

def test_argument(): 
    assert hello("David") == "hello, David"  # This will also fail because hello prints instead of returning a value

    