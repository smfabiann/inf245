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


# algoritmos de conversion a decimal
# binario a decimal
def bin_dec(n):
    i = 0
    r = 0
    for c in n[::-1]:
        r+= int(c) * (2 ** i)
        i += 1
    return r

# octal a decimal
def oct_dec(n):
    i = 0
    r = 0
    for c in n[::-1]:
        r += int(c) * (8 ** i)
        i += 1

    return r
# hexadecimal a decimal
def hex_dec(n):
    i = 0
    r = 0
    n = n.upper()
    hex_chars = "0123456789ABCDEF"
    for c in n[::-1]:
        valor = hex_chars.index(c)
        r += valor * (16 ** i)
        i += 1
    return r


entrada = input("firewall → genera n´umero aleatorio 1-63 y lo muestra en binario\n"
                "servidor → genera n´umero aleatorio 1-511 y lo muestra en octal\n"
                "memoria → genera n´umero aleatorio 1-4095 y lo muestra en hexadecimal\n")

# binario
if entrada == "firewall":
    n = random.randint(1,63)
    print("Generando numero decimal, se transformara en binario...")
    binario = dec_bin(n)
    print("----> " + binario)

    print(f"Tu reto es desifrar el numero binario y pasarlo a decimal, escribelo:")

    r = input()
    if not r.isdigit():
        print("Debes ingresar un numero valido")
        exit(1)

    print("Se transformara el numero binario a decimal...")
    print(f"{binario}  -------> {bin_dec(binario)}")
    if int(r) == n:
        print("Correcto!!!")
    else:
        print(f"Incorrecto, el numero era {n}")

# octal
if entrada == "servidor":
    n = random.randint(1, 511)
    print("Generando numero decimal, se transformara en octal...")
    octal = dec_oct(n)
    print("----> " + octal)

    print("Tu reto es descifrar el numero octal y pasarlo a decimal, escríbelo:")

    r = input()
    if not r.isdigit():
        print("Debes ingresar un numero valido")
        exit(1)

    print("Se transformara el numero octal a decimal...")
    print(f"{octal}  -------> {oct_dec(octal)}")
    if int(r) == n:
        print("Correcto!!!")
    else:
        print(f"Incorrecto, el numero era {n}")

# hexadecimal
elif entrada == "memoria":
    n = random.randint(1, 4095)
    print("Generando numero decimal, se transformara en hexadecimal...")
    hexa = dec_hex(n)
    print("----> " + hexa)

    print("Tu reto es descifrar el numero hexadecimal y pasarlo a decimal, escríbelo:")

    r = input()
    if not r.isdigit():
        print("Debes ingresar un numero valido")
        exit(1)

    print("Se transformara el numero hexadecimal a decimal...")
    print(f"{hexa}  -------> {hex_dec(hexa)}")
    if int(r) == n:
        print("Correcto!!!")
    else:
        print(f"Incorrecto, el numero era {n}")

else:
    print("Pao")
    exit(1)