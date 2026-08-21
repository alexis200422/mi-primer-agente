def dividir(a, b):
    if b == 0:
        raise ValueError("El divisor no puede ser cero")
    return a / b

def calcular_promedio(lista_numeros):
    total = 0
    for n in lista_numeros:
        total = total + n
    return total / len(lista_numeros)

if __name__ == "__main__":
    try:
        print(dividir(10, 0))
    except ValueError as e:
        print(f"Error: {e}")