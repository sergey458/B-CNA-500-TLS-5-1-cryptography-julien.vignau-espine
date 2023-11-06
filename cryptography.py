##
## EPITECH PROJECT, 2023
## B-CNA-500-TLS-5-1-cryptography-julien.vignau-espine
## File description:
## cryptography
##

import sys
import help as help
import xor as xor

if __name__ == "__main__":
    if (sys.argv[1] == "--help") :
        help.print_help()
    if (sys.argv[1] == "-xor") :
        if (sys.argv[2] == "-c") :
            result = xor.xor_hex_strings(sys.argv[4], sys.argv[5]) # /!\ args should not be used like this
        if (sys.argv[2] == "-d") :
            result = xor.xor_hex_strings(sys.argv[4], sys.argv[5])
    print(result) # /!\ result should not be used like this
