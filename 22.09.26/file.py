def func(a, b):
    print(a * b)
def uczen(name, age = 18):
    print(f"Witaj {name} masz {age} lat")
def add(a, b):
    print(a + b)
def sub(a, b):
    print(a - b)
def multi(a, b):
    print(a * b)
def devi(a, b):
    print(a / b)
def ticketPrice(age, basePrice = 30):
    if(age < 12):
        basePrice = 15
    elif(age >=12 and age <=17):
        basePrice = 20
    print(basePrice)
def product(name, price, amount):
    print(f"Nazwa: {name}, Cena za sztukę: {price}, Ilość: {amount}, Cena za wszystko {price * amount} ")
if __name__=="__main__":
    # a = int(input("podaj liczbe: "))
    # b = int(input("podaj liczbe: "))
    # func(a, b)
    # uczen("Mar")
    # uczen("Mar", 17)
    # add(1,2)
    # sub(1,2)
    # multi(2,2)
    # devi(3,6)
    # ticketPrice(3)
    # ticketPrice(13)
    # ticketPrice(18)
    product("laptop", 3000, 2)