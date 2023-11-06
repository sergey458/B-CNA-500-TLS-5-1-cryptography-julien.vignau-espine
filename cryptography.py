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

def main():
    message = input()
    if (sys.argv[1] == "--help") :
        help.print_help()
    if (sys.argv[1] == "-xor") :
        if (sys.argv[3] == "-b"):
            error_handling.xor_error_handling(message, sys.argv[4]) # /!\ args should not be used like this
            result = xor.xor_hex_strings(message, sys.argv[4]) # /!\ args should not be used like this
        else:
            result = xor.xor_hex_strings(message, sys.argv[3]) # /!\ args should not be used like this
    print(result) # /!\ result should not be used like this
