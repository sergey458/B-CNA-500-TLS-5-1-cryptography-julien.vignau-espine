##
## EPITECH PROJECT, 2023
## B-CNA-500-TLS-5-1-cryptography-julien.vignau-espine
## File description:
## help
##

def print_help():
    print("USAGE")
    print("     ./mypgp [-xor | -aes | -rsa] [-c | -d] [-b] KEY")
    print("     the MESSAGE is read from standard input")
    print("DESCRIPTION")
    print("     -xor        computation using XOR algorithm")
    print("     -aes        computation using AES algorithm")
    print("     -rsa        computation using RSA algorithm")
    print("     -c          MESSAGE is clear and we want to cipher it")
    print("     -d          MESSAGE is ciphered and we want to decipher it")
    print("     -b          block mode: for xor and aes, only works on one bloc MESSAGE and KEY must be of the same size")
    print("     -g P Q      for RSA only: generate a public and private key pair from the prime number P and Q")