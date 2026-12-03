'''
Siempre ir a la mayor distancia posible
Baldosas de r o y g b v
            6 1 2 3 4 5

Empiezo en r
tengo instrucciones g r o o v y y o y o
                    3 6 1 1 5 2 2 1 2 1

r o y g b v
^

Empiezo con las instrucciones más altas: salto 6 veces

r o y g b v
^

las nuevas instrucciones: g o o v y y o y o
                          3 1 1 5 2 2 1 2 1
Nueva instrucciones: r

Luego salto a la más alta: 5
r o y g b v
          ^

las nuevas instrucciones: g o o y y o y o
                          3 1 1 2 2 1 2 1
Nueva instrucciones: rv
Luego salto a la más alta: 3
r o y g b v
      ^   
las nuevas instrucciones: o o y y o y o
                          1 1 2 2 1 2 1
Nueva instrucciones: rvg
Luego salto a la más alta: 2
r o y g b v
    ^     
las nuevas instrucciones: o o y o y o
                          1 1 2 1 2 1
Nueva instrucciones: rvgy
Luego salto a la más alta: 2
r o y g b v
    ^     
las nuevas instrucciones: o o o y o
                          1 1 1 2 1
Nueva instrucciones: rvgyy
Luego salto a la más alta: 2
r o y g b v
    ^     
las nuevas instrucciones: o o o o
                          1 1 1 1
Nueva instrucciones: rvgyyy
Luego salto a la más alta: 1
r o y g b v
las nuevas instrucciones: o o o
                          1 1 1
Nueva instrucciones: rvgyyyo
Luego salto a la más alta: 1
r o y g b v
  ^      
'''
