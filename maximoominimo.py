def vigia_numeros(cadena):
    
    numeros = [int(n) for n in cadena.split()]
    
    # Obtenemos el mayor y el menor
    maximo = max(numeros)
    minimo = min(numeros)
    
    
    return f"{maximo} {minimo}"


entrada = "10 5 -3 8 20"
print(vigia_numeros(entrada)) 