word = input("Input: ")
newword = ""
for letter in word:
    if letter.lower() not in ["a", "e", "i", "o", "u"]:
        newword += letter
print("Output: ", newword)
