for i in range(1, 101):
    if i % 5 == 0 and i % 3 == 0:
        print(f"{i}FizzBuzz")
    elif i % 3 == 0:
        print(f"{i}Fizz")
    elif i % 5 == 0:
        print(f"{i}Buzz")
    else:
        print(f"{i}")


for i in range(1, 101):
    salida = ""
    if i % 3 == 0:
        salida += "Fizz"
    if i % 5 == 0:
        salida += "Buzz"
    print(salida or i)


def devolverFizzBuzz(n):
    salida = ""
    if n % 3== 0:
        salida+="Fizz"
    if n % 5 == 0:
        salida +="Buzz"
    return salida or str(n)

for i in range(1, 101):
    print(devolverFizzBuzz(i))



print(devolverFizzBuzz(7))
print(devolverFizzBuzz(15))