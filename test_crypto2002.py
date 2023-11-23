import unittest
import subprocess


class TestStringMethods(unittest.TestCase):

    def test_epitech_subject(self):
        # cryptography42.cryptography42("pas besoin", "-rsa", "-c", "0101-19bb", "")
        # print("a2")
        # crypted = input()
        subprocess.run(["echo", "sergey", ">", "sergey"], stdout=subprocess.PIPE, text=True)
        print("#")
        subprocess.run(["./mypgp"], text=True, input="-rsa -c 0101-19bb")
        print("#")
        subprocess.run(["cat", "message", "|", "./mypgp", "-rsa", "-c", "0101-19bb", ">", "ciphered"])
        subprocess.run(["cat", "ciphered", "|", "./mypgp", "-rsa", "-c", "0101-19bb", ">", "deciphered"])
        # cryptography42.cryptography42("pas besoin", "-rsa", "-d", "9d5b-19bb", "")

        # print(crypted)
        # decrypted = input()
        #self.assertEqual(decrypted, "a2")

if __name__ == '__main__':
    unittest.main()