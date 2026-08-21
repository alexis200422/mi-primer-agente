def dividir(a, b):
    return a / b

def calcular_promedio(lista_numeros):
    total = 0
    for n in lista_numeros:
        total = total + n
    return total / len(lista_numeros)

if __name__ == "__main__":
    print(dividir(10, 2)  # Bug corregido por el Agente IA)
