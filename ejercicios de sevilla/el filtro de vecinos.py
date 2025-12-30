def unique_in_order(secuencia):
    resultado = []
    ultimo_visto = None
    
    for elemento in secuencia:
        
        if elemento != ultimo_visto:
            resultado.append(elemento)
            ultimo_visto = elemento
            
    return resultado

# El ejemplo a seguir:                       # Resultado a salir:
print(unique_in_order("AAAABBBCCDAABBB")) # ['A', 'B', 'C', 'D', 'A', 'B']
print(unique_in_order("ABBCcAD"))           # ['A', 'B', 'C', 'c', 'A', 'D']
print(unique_in_order([1, 2, 2, 3, 3]))    # [1, 2, 3]