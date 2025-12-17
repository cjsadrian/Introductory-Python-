#Caesar cipher - Encriptacion de mensajes
def caesar(text, shift, encrypt=True): #El tercer parámetro es usado para encriptar (True) o desencriptar un mensaje (False)
    #Validacion
    if not isinstance(shift, int):
        return "Shift must be an integer value."
    if shift<1 or shift>25:
        return "Shift must be an integer between 1 and 25."
    if encrypt == False:
        shift = -shift

    alphabet = "abcdefghijklmnopqrstuvwxyz"

    shifted_alphabet = alphabet[shift:] + alphabet[0:shift]

    #Impresion del alfabeto movido
    #print(shifted_alphabet)

    #Translation table
    translation_table = str.maketrans(alphabet+alphabet.upper(), shifted_alphabet + shifted_alphabet.upper())    #print(translation_table)
    encrypted_text = text.translate(translation_table)
    #Encriptacion
    return encrypted_text

#Para encriptar un mensaje
def encrypt(text, shift):
    return caesar(text,shift)

#Para conocer un mensaje encriptado
def decrypt(text, shift):
    return caesar(text, shift, False)

#TESTS
#encrypted_text = encrypt("freeCodeCamp", 3)
#print(encrypted_text)

encrypted_text = "Pbhentr vf sbhaq va hayvxryl cynprf."
decrypted_text = decrypt(encrypted_text, 13)
print(decrypted_text)