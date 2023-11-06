##
## EPITECH PROJECT, 2023
## B-CNA-500-TLS-5-1-cryptography-julien.vignau-espine
## File description:
## utils
##

def transform_to_hexa(string):
    """transform a string into a hex string

    Args:
        string (string): the string to transform

    Returns:
        string: the hex string
    """
    hex_string = ""
    for char in string:
        hex_string += format(ord(char), '02x')
    return hex_string

def transform_to_string(hex_string):
    """transform a hex string into a string

    Args:
        hex_string (string): the hex string to transform

    Returns:
        string: the string
    """
    string = ""
    for i in range(0, len(hex_string), 2):
        string += chr(int(hex_string[i:i+2], 16))
    return string