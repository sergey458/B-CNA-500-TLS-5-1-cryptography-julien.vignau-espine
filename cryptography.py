#!/usr/bin/python3
##
## EPITECH PROJECT, 2023
## B-CNA-500-TLS-5-1-cryptography-julien.vignau-espine
## File description:
## cryptography
##

import sys
import help as help
import xor as xor
import error_handling as error_handling
import rsa

def remove_0x_from_hex_value(hexVal):
    strHexVal1 = ""
    strHexVal2 = ""
    strHexVal1 = hexVal
    strHexVal2 = strHexVal1[2:]
    return strHexVal2

def convert_character_list_to_int_list(message, messageInInt):
    for i in range(len(message)):
        messageInInt.append(ord(message[i]))
    return 0

def main():
    if (sys.argv[1] == "--help") :
        help.print_help()
    if (sys.argv[1] == "-xor") :
        message = input()
        if (sys.argv[3] == "-b"):
            error_handling.xor_error_handling(message, sys.argv[4]) # /!\ args should not be used like this
            result = xor.xor_hex_strings(message, sys.argv[4]) # /!\ args should not be used like this
        else:
            result = xor.xor_hex_strings(message, sys.argv[3]) # /!\ args should not be used like this
        print(result) # /!\ result should not be used like this

    if (len(sys.argv) == 5 and sys.argv[2] == "-g"):
        publicKey = [0, 0]
        privateKey = [0, 0]
        P = "0"
        Q = "0"
        P = sys.argv[3]
        Q = sys.argv[4]

        rsa.generate_keys(publicKey, privateKey, int(P, 16), int(Q, 16))

        print(f"public key: {remove_0x_from_hex_value(hex(publicKey[0]))}-{remove_0x_from_hex_value(hex(publicKey[1]))}")
        print(f"private key: {remove_0x_from_hex_value(hex(privateKey[0]))}-{remove_0x_from_hex_value(hex(privateKey[1]))}")

    if (len(sys.argv) == 4 and sys.argv[2] == "-c"):
        KEY = sys.argv[3]
        publicKey = KEY.split("-")
        publicKey[0] = int(publicKey[0], 16)
        publicKey[1] = int(publicKey[1], 16)

        message = "!9~"
        messageInInt = []
        convert_character_list_to_int_list(message, messageInInt)
        cipherInInt = []
        cipher = ""
        rsa.encrypt(publicKey, messageInInt, cipherInInt)

        for i in range(len(cipherInInt)):
            cipher = cipher + (remove_0x_from_hex_value(hex(cipherInInt[i])))

        print(cipher)

    if (len(sys.argv) == 4 and sys.argv[2] == "-d"):
        KEY = sys.argv[3]
        privateKey = KEY.split("-")
        privateKey[0] = int(privateKey[0], 16)
        privateKey[1] = int(privateKey[1], 16)

        cipher = "374214daaf4eb45"
        messageInInt = []
        rsa.decrypt(privateKey, cipher, messageInInt)

        message = ""
        for i in range(len(messageInInt)):
            message = message + chr(messageInInt[i])

        print(message)

