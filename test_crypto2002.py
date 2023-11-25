import unittest
import subprocess


class TestStringMethods(unittest.TestCase):

    def test_epitech_subject(self):
        result = ""
        subprocess.run('echo "2a" > message2002', shell=True, text=True)
        subprocess.run('cat message2002 | ./mypgp -rsa -c d0f-bb19 > ciphered2002', shell=True, text=True)
        subprocess.run('cat ciphered2002 | ./mypgp -rsa -d 29fb-bb19 > result2002', shell=True, text=True)
        f = open("result2002", "r")
        result = f.read()
        result = result[0:len(result) - 1]
        f.close()
        subprocess.run('rm message2002', shell=True, text=True)
        subprocess.run('rm ciphered2002', shell=True, text=True)
        subprocess.run('rm result2002', shell=True, text=True)
        errorM = ""
        self.assertEqual(result, "2a", errorM)
        print()
        print("Epitech subject test: Success")
        print()

if __name__ == '__main__':
    unittest.main()