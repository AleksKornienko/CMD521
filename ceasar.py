text=input("Enter your message: ")
cipher = ''
for char in text:
    if not char.isalpha():

        continue
    char = char.upper()
    print(f"Upper litteral - {char}")
    print(f"ASCII code literal {char} in {ord(char)}")
    code = ord(char) + 3
    print(f"Здвиг на одну позицію {code}")
    if code > ord('X'):
        code = ord('A')
    elif code > ord('W'):
        code = ord('B')
    elif code > ord('Z'):
        code = ord('C')
    cipher += chr(code)
    print(f"ASCII code {code} literal {chr(code)}")
    print(f"Формування строки {cipher}")
print(text)
print(cipher)
print("===========")
txt=''
for char in cipher:
    code = ord(char) - 3
    if code > ord('A'):
        code = ord('X')
    if code > ord('B'):
        code = ord('W')
    if code > ord('C'):
        code = ord('Z')
    txt += chr(code)
print(txt)
