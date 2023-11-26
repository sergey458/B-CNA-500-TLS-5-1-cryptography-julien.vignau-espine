import unittest
import subprocess
import string
import random
from random import randint


def generate_random_string():
    randomStr = ""
    length = randint(1, 15)
    characters = []
    characters = string.ascii_letters + string.digits + string.punctuation
    for i in range(length):
        randomC = random.choice(characters)
        if (randomC != '"' and randomC != "'" and randomC != "`" and randomC != "\\" and randomC != "$"):
            randomStr = randomStr + randomC
        else:
            i-=1
    return randomStr


class TestStringMethods(unittest.TestCase):

    def test_rsa(self):
        print()
        numberOfTests = input("Number of tests : ")
        print()
        if (numberOfTests.isnumeric() == False):
            return 84
        for i in range(1, int(numberOfTests) + 1):
            randomStr = generate_random_string()
            print("  ", randomStr)
            subprocess.run('./mypgp -rsa -g > keys2002', shell=True, text=True)
            file = open("keys2002", "r")
            keys = file.read()
            listKeys = keys.split("\n")
            listKeys[0] = listKeys[0].split(": ")[1]
            listKeys[1] = listKeys[1].split(": ")[1]

            bashCommand = f"echo \"{randomStr}\" > message2002"
            subprocess.run(bashCommand, shell=True, text=True)
            bashCommand = f'cat message2002 | ./mypgp -rsa -c {listKeys[0]} > ciphered2002'
            subprocess.run(bashCommand, shell=True, text=True)
            bashCommand = f'cat ciphered2002 | ./mypgp -rsa -d {listKeys[1]} > result2002'
            subprocess.run(bashCommand, shell=True, text=True)

            f = open("result2002", "r")
            result = f.read()
            result = result[0:len(result) - 1]

            f.close()
            file.close()
            subprocess.run('rm keys2002', shell=True, text=True)
            subprocess.run('rm message2002', shell=True, text=True)
            subprocess.run('rm ciphered2002', shell=True, text=True)
            subprocess.run('rm result2002', shell=True, text=True)
            print("=>", result)
            print("public key:", listKeys[0])
            print("private key:", listKeys[1])
            self.assertEqual(randomStr, result)
            print(i, "RSA test: Success")
            print()
        return 0
    
    def test_epitech_subject_rsa(self):
        subprocess.run('echo "2a" > message2002', shell=True, text=True)
        subprocess.run('cat message2002 | ./mypgp -rsa -c d0f-bb19 > ciphered2002', shell=True, text=True)
        subprocess.run('cat ciphered2002 | ./mypgp -rsa -d 29fb-bb19 > result2002', shell=True, text=True)
        f = open("result2002", "r")
        result = ""
        result = f.read()
        result = result[0:len(result) - 1]
        f.close()
        subprocess.run('rm message2002', shell=True, text=True)
        subprocess.run('rm ciphered2002', shell=True, text=True)
        subprocess.run('rm result2002', shell=True, text=True)
        print()
        print("2a => 2a")
        self.assertEqual("2a", result)
        print("Epitech subject RSA test: Success")


if __name__ == '__main__':
    unittest.main()
