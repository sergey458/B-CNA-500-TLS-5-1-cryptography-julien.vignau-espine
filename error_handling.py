##
## EPITECH PROJECT, 2023
## B-CNA-500-TLS-5-1-cryptography-julien.vignau-espine
## File description:
## error_handling
##

def xor_error_handling(message, key):
    """handle errors for xor

    Args:
        message (string): message to encrypt
        key (string): key to encrypt the message with
    """
    if (len(message) != len(key)):
        print("Error: the message and the key must be of the same size")
        exit(84)