# main file
# 
# just like democrack, DONT EDIT RANDOM STUFF!!!

import sys
import hashlib

# keeps python from whining if you enter like 1000 wrong inputs:
sys.setrecursionlimit(9999999)

# ---------------------
# Ascii Banner
# ---------------------

print(r"""      _                      _               _     _ 
     | |                    | |             | |   | |
   __| | ___ _ __ ___   ___ | |__   __ _ ___| |__ | |
  / _` |/ _ \ '_ ` _ \ / _ \| '_ \ / _` / __| '_ \| |
 | (_| |  __/ | | | | | (_) | | | | (_| \__ \ | | |_|
  \__,_|\___|_| |_| |_|\___/|_| |_|\__,_|___/_| |_(_)
                                                     
                                                     """)

# ---------------------
# Hashing section
# ---------------------

def hashFunction():
  print("\nInput text to be hashed:\n")
  tobehashed = input("> ")
  result = hashlib.sha256(tobehashed.encode()).hexdigest()
  print(f"\nSHA256 hash of {tobehashed} is: \n{result} \n")
  optionsMenu()

# ---------------------
# Options menu
# ---------------------

def optionsMenu():
  print("Choose an option (or type exit to exit):")
  print("1: Hasher Tool\n")
  a = input("> ")
  if a == "1":
    hashFunction()
  elif a == "exit":
    sys.exit("\nexited via shortcut")
  else:
    print("\ninvalid choice\n\n")
    optionsMenu()

optionsMenu()
