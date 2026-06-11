word = input("camelCase: ")
newword = ""
for letter in word:
    if letter.isupper():
        newletter = "_" + letter.lower()
        newword += newletter
    else:
        newword += letter

print(newword)

