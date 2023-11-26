

def encrypt(sKey, messageInInt, cipherInInt):
    for i in range(len(messageInInt)):
        cipherInInt.append(messageInInt[i] * sKey)
    return 0

def decrypt(sKey, cipher, messageInInt):
    start = 0
    character = 0
    for i in range(1, len(cipher) + 1):
        character = int(cipher[start:i], 16) / sKey
        modulo = int(cipher[start:i], 16) % sKey
        if (32 <= character <= 126 and modulo == 0):
            messageInInt.append(int(character))
            start = i
    return 0
