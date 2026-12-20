from sayings import hello               #così importiamo la nostra libreria, e possiamo usare le funzioni hello e goodbye che abbiamo creato in sayings.py

import sys



if len(sys.argv) == 2:
    hello( sys.argv[1]) 

