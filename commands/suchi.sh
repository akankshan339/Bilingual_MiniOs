import os

def suchi_command():
    print("डायरेक्टरी की सामग्री:")
    files = os.listdir()
    for f in files:
        print(f)
