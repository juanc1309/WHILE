import random
print("Piedra, papel o tijera\n")

j1 = 0
j2 = 0
g_o_p = ""

while g_o_p != "gano":
    j2 = random.randint(1, 3)
    print("1. Piedra, 2. Papel y 3. Tijera")
    j1 = int(input("\nIngrese un número entero entre el 1 al 3: "))
    while (j1 < 1) or (j2 > 3):
        j1 = int(input("\nIngrese un número válido: "))
    
    if j1 == j2:
        print("\nEMPATE")

    elif (j1 == 1) and (j2 == 2):
        g_o_p = "perdio"
        print(g_o_p.upper())

    elif (j1 == 1) and (j2 == 3):
        g_o_p = "gano"
        print(g_o_p.upper())

    elif (j1 == 2) and (j2 == 1):
        g_o_p = "gano"
        print(g_o_p.upper())

    elif (j1 == 2) and (j2 == 3):
        g_o_p = "perdio"
        print(g_o_p.upper())

    elif (j1 == 3) and (j2 == 1):
        g_o_p = "perdio"
        print(g_o_p.upper())

    elif (j1 == 3) and (j2 == 2):
        g_o_p = "gano"
        print(g_o_p.upper())