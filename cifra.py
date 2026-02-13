n = "00b83e1f24c1955b32dd0e635ac126"+\
    "aea92b8f0c925bfbf6050ef497b731"+\
    "f42c8c656965a5b464093bcd3d9d83"+\
    "19c411fde9ef3a2ba2955d3e5b3708"+\
    "140f22eed316b2edd61473f7caed10"+\
    "f086a51717a3b4d89b8b7610c5320f"+\
    "9bf606b31f7acebbe5bfb0f58c0180"+\
    "6c8d9d251ab17477d9a1eb18f7ed1c"+\
    "d7f851e63c6c45f8de063e70051a4c"+\
    "8535d1412a3fb447b34e3fe71f991f"+\
    "14bb810ce82eb3b92462ebb581a204"+\
    "cc2bec63a35051f52e3c9b4a6f8f00"+\
    "fd59ad9f6039f7bd86f80833cd81df"+\
    "a0975b4de029845aa4a2841339c7d5"+\
    "d72abbba96388ba00a932b45271767"+\
    "ce7eb8533f59157ce3402fd2f06a94"+\
    "8fb333d6a405a5e1d8fdb31708e03c"+\
    "e82f"


decimale = int(n, 16)

#messaggio;
M = "VIVA EL FOOTBALL YILDIZ"
Mi = int(M.encode("utf-8").hex(), 16)

e = 3 

#cifrato: 
cifrato = pow(Mi, e, decimale)
print(cifrato)

d = "MIIBCAKCAQEAuD4fJMGVWzLdDmNawSauqSuPDJJb+/YFDvSXtzH0LIxlaWWltGQJ"+\
    "O809nYMZxBH96e86K6KVXT5bNwgUDyLu0xay7dYUc/fK7RDwhqUXF6O02JuLdhDF"+\
    "Mg+b9gazH3rOu+W/sPWMAYBsjZ0lGrF0d9mh6xj37RzX+FHmPGxF+N4GPnAFGkyF"+\
    "NdFBKj+0R7NOP+cfmR8Uu4EM6C6zuSRi67WBogTMK+xjo1BR9S48m0pvjwD9Wa2f"+\
    "YDn3vYb4CDPNgd+gl1tN4CmEWqSihBM5x9XXKru6ljiLoAqTK0UnF2fOfrhTP1kV"+\
    "fONAL9LwapSPszPWpAWl4dj9sxcI4DzoLwIBAw=="

decimale1 = int(d, 16)

M = cifrato 
Mi2 = int(M.encode("utf-8").hex(), 16)

cifrato2 = pow(Mi2, e, decimale1)
print(cifrato2)