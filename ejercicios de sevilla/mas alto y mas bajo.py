def altos_y_bajos(cadena_entrada):
    
    numeros = [int(x) for x in cadena_entrada.split()]
    
    # ponemos el maximo y el minimo de la lista y saludos:
    maximo = max(numeros)
    minimo = min(numeros)
    
    # 3. se fortameta el resultado solicitado: "MAX MIN"
    return f"{maximo} {minimo}"

# la prueba final:                               # resultado a salir
print(altos_y_bajos("1 2 3 4 5"))                 # 5 1
print(altos_y_bajos("1 2 -3 4 5"))                # 5 -3 
print(altos_y_bajos("1 9 3 4 -5"))                 # 9 -5
print(altos_y_bajos("13"))                         # 13 13 