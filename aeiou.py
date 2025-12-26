def contar_vocales(comentario):
    
    vocales = "aeiou"
    contador = 0
    
    
    for letra in comentario:
    
        if letra in vocales:
            contador += 1
            
    return contador


mensaje = "hola como te llamas"
resultado = contar_vocales(mensaje)
print(f"El número de vocales es: {resultado}")