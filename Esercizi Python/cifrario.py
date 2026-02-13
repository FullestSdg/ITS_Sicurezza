parola:str = input("Inserisci una frase: ")
valore_segreto:int = int(input("Inserisci un valore segreto: "))

lista_numeri_cifrati:list[int] = []

# VERSIONE BRUTTA BLEAH 🤮
'''
for letters in parola:

    new_letter = ord(letters) ^ valore_segreto

    lista_numeri_cifrati.append(new_letter)

print(lista_numeri_cifrati)

stringa2 = "" 

for numbers in lista_numeri_cifrati:

    new_value = numbers ^ valore_segreto

    stringa2 += chr(new_value)

print(stringa2)
'''

# VERSIONE BELLA 😎

print("".join([chr(number ^ valore_segreto) for number in [ord(letter) ^ valore_segreto for letter in parola]]))