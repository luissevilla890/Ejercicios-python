def vigia_numeros(cadena):
    # Convertimos la cadena en una lista de números enteros
    numeros = [int(n) for n in cadena.split()]
    
    # Obtenemos el mayor y el menor
    maximo = max(numeros)
    minimo = min(numeros)
    
    # Retornamos el resultado como cadena
    return f"{maximo} {minimo}"

# Ejemplo de uso:
entrada = "10 5 -3 8 20"
print(vigia_numeros(entrada)) # Salida: "20 -3"