import random
import string

#VALIDATION LENGTH

password_length = input("Enter the password length: ")

if not password_length.isdigit():
    print("Please enter digits.")

password_length = int(password_length)

if password_length < 8:
    print("Password must be at least 8 characters.")

length = password_length
print("Valid length:", length)

#χαρακτήρες

letters = string.ascii_letters
digits = string.digits
symbols = string.punctuation

#αφαίρεση συγκεκριμένων συμβόλων

remove_symbs = set(",.<>/?;:\\'|]}[{=+-_^()`~")
symbols = ''.join(x for x in symbols if x not in remove_symbs)

randWords = ["apple", "house", "water", "light", "music", "phone", "table", "chair", "window", "door", "coffee", "bread", "cheese", "sugar", "salt", "river", "beach", "sun", "moon", "star", "cloud", "rain", "wind", "tree", "flower", "grass", "stone", "road", "car", "train", "plane", "book", "paper", "pen", "clock", "watch", "bag", "shirt", "shoes", "hat", "glass", "plate", "spoon", "fork", "knife", "bed", "pillow", "blanket", "dream", "smile", "laugh", "happy", "simple", "quick", "bright", "cool", "fresh", "clean", "soft", "strong"]

level1_ch = digits
level2_ch = letters + digits
level3_ch = letters + symbols
level4_ch = letters + digits + symbols

#VALIDATION LEVEL

password_level = input("Enter the password level (1-4): ")

if password_level not in ["1", "2", "3", "4"]:
    print("Please enter a number from 1 to 4.")

#επιλογή χαρακτήρων

if password_level == "1":
    chars = level1_ch
elif password_level == "2":
    chars = level2_ch
elif password_level == "3":
    chars = level3_ch
else:
    chars = level4_ch

#δημιουργία password

randWord = random.choice(randWords)
randWordLen = len(randWord)

passwordCh = "".join(random.choice(chars) for _ in range(length - randWordLen))

print("Your password is:", f"{randWord}{passwordCh}")
print("MAKE SURE YOU SAVED THE CODE!")
