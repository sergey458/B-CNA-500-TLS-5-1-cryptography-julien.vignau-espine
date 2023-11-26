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
import pgp
import rsa
import string
import random
from random import randint

def choose_1_random_large_numbers():
    n = 0
    n = randint(6000, 60000)
    return n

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

def cryptography42(binary_name, flag1, flag2, flag3_key_p, key_q):
    if (flag1 == "--help") :
        help.print_help()
    if (flag1 == "-xor") :
        message = input()
        if (flag3_key_p == "-b"):
            error_handling.xor_error_handling(message, key_q)
            result = xor.xor_hex_strings(message, key_q)
        else:
            result = xor.xor_hex_strings(message, flag3_key_p)
        print(result)

    if (flag1 == "-rsa" and flag2 == "-g"):
        publicKey = [0, 0]
        privateKey = [0, 0]
        P = "0"
        Q = "0"
        if (flag3_key_p != ""):
            P = flag3_key_p
        if (key_q != ""): 
            Q = key_q

        rsa.generate_keys(publicKey, privateKey, int(P, 16), int(Q, 16))

        print(f"public key: {remove_0x_from_hex_value(hex(publicKey[0]))}-{remove_0x_from_hex_value(hex(publicKey[1]))}")
        print(f"private key: {remove_0x_from_hex_value(hex(privateKey[0]))}-{remove_0x_from_hex_value(hex(privateKey[1]))}")

    if (flag1 == "-rsa" and flag2 == "-c"):
        KEY = flag3_key_p
        publicKey = KEY.split("-")
        publicKey[0] = int(publicKey[0], 16)
        publicKey[1] = int(publicKey[1], 16)

        message = input() # hex
        messageInInt = []
        convert_character_list_to_int_list(message, messageInInt) # hex => A[int]
        cipherInInt = []
        cipher = ""
        rsa.encrypt(publicKey, messageInInt, cipherInInt) # A[int] => B[int]

        for i in range(len(cipherInInt)):
            cipher = cipher + (remove_0x_from_hex_value(hex(cipherInInt[i]))) # B[int] => hex

        print(cipher)

    if (flag1 == "-rsa" and flag2 == "-d"):
        KEY = flag3_key_p
        privateKey = KEY.split("-")
        privateKey[0] = int(privateKey[0], 16)
        privateKey[1] = int(privateKey[1], 16)

        cipher = input() # hex
        messageInInt = []
        rsa.decrypt(privateKey, cipher, messageInInt) # hex => B[int] => A[int]

        message = ""
        for i in range(len(messageInInt)):
            message = message + chr(messageInInt[i]) # A[int] => hex

        print(message)

    if (flag1 == "-pgp" and flag2 == "-c"):
        KEY = flag3_key_p
        publicKey = KEY.split("-")
        publicKey[0] = int(publicKey[0], 16)
        publicKey[1] = int(publicKey[1], 16)

        message = input()
        sKey = choose_1_random_large_numbers()
        messageInInt = []
        convert_character_list_to_int_list(message, messageInInt)
        cipherInInt = []
        pgp.encrypt(sKey, messageInInt, cipherInInt)

        sKeyInInt = []
        convert_character_list_to_int_list(str(sKey), sKeyInInt)
        sKeyCipheredInInt = []
        rsa.encrypt(publicKey, sKeyInInt, sKeyCipheredInInt) 

        cipher = ""
        for i in range(len(sKeyCipheredInInt)):
            cipher = cipher + (remove_0x_from_hex_value(hex(sKeyCipheredInInt[i])))
        for i in range(len(cipherInInt)):
            cipher = cipher + (remove_0x_from_hex_value(hex(cipherInInt[i])))

        print(cipher)

    if (flag1 == "-pgp" and flag2 == "-d"):
        KEY = flag3_key_p
        privateKey = KEY.split("-")
        privateKey[0] = int(privateKey[0], 16)
        privateKey[1] = int(privateKey[1], 16)

        cipher = input()
        sKeyInInt = []
        cipher = rsa.decrypt_symmetric_key(privateKey, cipher, sKeyInInt)

        sKey = ""
        for i in range(len(sKeyInInt)):
            sKey = sKey + chr(sKeyInInt[i])

        messageInInt = []
        pgp.decrypt(int(sKey), cipher, messageInInt)

        message = ""
        for i in range(len(messageInInt)):
            message = message + chr(messageInInt[i])
        print(message)

def main():
    args = ["", "", "", "", ""]
    #xor_error_handling(message, key)
    for i in range(len(sys.argv)):
        args[i] = sys.argv[i]
    cryptography42(args[0], args[1], args[2], args[3], args[4])
