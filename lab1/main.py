import random

def dec_bin(n):
    holder = ""
    while (n > 0):
        holder += str(n % 2)
        n = n // 2
    return holder[::-1]

def dec_oct(n):
    holder = ""
    while (n > 0):
        holder += str(n % 8)
        n = n // 8
    return holder[::-1]

def dec_hex(n):
    holder = ""
    hex_chars = "0123456789ABCDEF"

    while (n > 0):
        holder += str(hex_chars[n % 16])
        n = n // 16
    return holder[::-1]


entrada = input("firewall → genera n´umero aleatorio 1-63 y lo muestra en binario\n"
                "servidor → genera n´umero aleatorio 1-511 y lo muestra en octal\n"
                "memoria → genera n´umero aleatorio 1-4095 y lo muestra en hexadecimal\n")

# binario
if entrada == "firewall":
    n = random.randint(1,63)
    binario = dec_bin(n)
    print("---->" + binario)

    print(f"Dame el numero pero en decimal: ")

    r = int(input())

    if (r == n):
        print("Correcto, desifraste corretamente el numero")
    else:
        print(f"Incorrecto, el numero era {n}")
# octal
if entrada == "servidor":
    n = random.randint(1, 511)
    octal = dec_oct(n)
    print("---->" + octal)

    print(f"Dame el numero pero en octal: ")

    r = int(input())

    if (r == n):
        print("Correcto")
    else:
        print(f"Incorrecto, el numero era {n}")
# hexadecimal
if entrada == "memoria":
    n = random.randint(1, 4095)
    hexa = dec_hex(n)
    print("---->" + hexa)

    print(f"Dame el numero pero en hexadecimal: ")

    r = int(input())

    if (r == n):
        print("Correcto")
    else:
        print(f"Incorrecto, el numero era {n}")

