'''#import math as m
#arr = [0,1,2,3,4,5]
#result = []
#for x in arr:
#    result.append(round(m.exp(x),2))
#print("Original array :",arr)
#print("Exponential: ", result)

import platform
#print(dir(platform))
# 1. Дані про операційну систему
print("ОС:", platform.system())          # Наприклад: Windows, Linux, Darwin (для macOS)
print("Реліз ОС:", platform.release())    # Наприклад: 10, 11, 5.15.0-generic
print("Версія ОС:", platform.version())    # Детальна збірка системи
print("Загальна інформація:", platform.platform()) # Все разом одним рядком

# 2. Дані про залізо (Hardware)
print("Архітектура:", platform.architecture()) # Наприклад: ('64bit', 'WindowsPE')
print("Тип машини:", platform.machine())       # Наприклад: AMD64, x86_64, arm64
print("Процесор:", platform.processor())       # Детальна назва процесора
print("Мережеве ім'я комп'ютера:", platform.node()) # Назва ПК в мережі (Hostname)

# 3. Дані про Python
print("Версія Python:", platform.python_version()) # Наприклад: 3.12.2
print("Компілятор:", platform.python_compiler())  # Яким компілятором збирали Python

import platform
import os
current_os = platform.system()
if current_os == "Windows":
    
    os.system("cls")
    print("Ви запустили скрипт на Windows !!!!!")
elif current_os in ["Linux","Darwin"]:
    os.system("clear")
    print(f"Ви запустили скрипт на {current_os}!")
else:
    print("Невідома ОС")
    
import sys

print(sys.builtin_module_names)

printMSG()

def printMSG(myMSG):
    print(myMSG)
    print("Welcome!!!!")
    

myMSG = "Hello World"
printMSG(myMSG)

def mdName(userName):
    newName = userName.upper()
    return newName
    print("WTF!!!!!!!")


name1 = input("Input your name: ")
print(mdName(name1))

def cal(a,b):
    return a+b

x = float(input("Enter x: "))
z = float(input("Enter z: "))

if cal(x,z) <= 0:
    y = 5*x+2*z
else:
    y = 10*x - 3*z

print(f"Result: {y}")

customerList=["Bob","Anna","Joe","Aleks","Nick","Joe","Greg","Ivan","Bob","Bob"]
def checkCustomer(a1,customerList):
    result = 0
    print("Позиція клієнта - ")
    for i in range(len(customerList)):
        if customerList[i] == a1:
            print(i)
            result += 1
    return result

myCutomer="Anna"
if checkCustomer(myCutomer,customerList)>2:
    print(f"Клієнт  {myCutomer} має знижку на товар.")
else:
    print(f"Клієнт  {myCutomer} немає знижки на товар.")




name2 = input("Enter login - ")
def mdName(userName):
    newName1 = userName.upper()
    newName2 = userName.lower()
    return newName1,newName2
NameUpper, NameLower = mdName(name2)

print(mdName(name2))
print(NameUpper)
print(NameLower) '''

users=[ ['user1', '111'],
        ['user2', '2222'],
        ['user3', '33333'],
        ['ako', '22211']]

def printInfo(*clients):
    for i in range(len(clients)):
        if i==0:
            print("Login {}".format(clients[i]))
        elif i==1:
            print("Password {}".format(clients[i]))


for user in users:
    #print(user)
    printInfo(*user)

































