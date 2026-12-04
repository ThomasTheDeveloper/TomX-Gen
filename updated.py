import random
import string
import subprocess
import time

s1 = string.ascii_lowercase
s2 = string.ascii_uppercase
s3 = string.digits
s4 = string.punctuation

passlen = int(input("Please Enter The Password Length: "))

s = []
s.extend(list(s1))
s.extend(list(s2))
s.extend(list(s3))
s.extend(list(s4))
random.shuffle(s)

# variable
password = "".join(s[0:passlen])
print(password)

# copies to clipboard
subprocess.run(["clip.exe"], input=password.encode("utf-8"), check=True)

print("Your new password has been automatically copied to your clipboard!")

time.sleep(7)
