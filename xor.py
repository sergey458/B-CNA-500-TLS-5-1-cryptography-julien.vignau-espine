##
## EPITECH PROJECT, 2023
## B-CNA-500-TLS-5-1-cryptography-julien.vignau-espine
## File description:
## implement the xor algorithm for encryption and decryption
##

def xor_encrypt(message, key):
    """encrypt a message using the xor algorithm

    Args:
        message (string): the message to encrypt
        key (string): the key to encrypt the message with

    Returns:
        string: the encrypted message
    """
    encrypted = ""
    for i in range(len(message)):
        encrypted_char = ord(message[i]) ^ ord(key[i % len(key)])
        encrypted += format(encrypted_char, '02x')
    return encrypted

def xor_decrypt(cipheredtext, key):
    """decrypt a ciphertext using the xor algorithm

    Args:
        cipheredtext (string): the ciphertext to decrypt
        key (string): the key to decrypt the ciphertext with

    Returns:
        string: the decrypted ciphertext
    """
    decrypted = ""
    for i in range(0, len(cipheredtext), 2):
        decrypted_char = int(cipheredtext[i:i+2], 16) ^ ord(key[i // 2 % len(key)])
        decrypted += chr(decrypted_char)
    return decrypted

def xor_hex_strings(hex_string1, hex_string2):
    """xor two hex strings

    Args:
        hex_string1 (string): the first hex string
        hex_string2 (string): the second hex string

    Returns:
        string: the result of the xor
    """
    int_val1 = int(hex_string1, 16)
    int_val2 = int(hex_string2, 16)
    xor_result = int_val1 ^ int_val2
    return format(xor_result, 'x')

def debug_demo():
    """demo of the xor algorithm
    """
    message = "68656c6c6f20776f726c64"
    key = "7665727920736563726574"

    ciphered = xor_hex_strings(message, key)
    print(ciphered)

    deciphered = xor_hex_strings(ciphered, key)
    print(deciphered)