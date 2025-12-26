def extraer_centro(texto):
    longitud = len(texto)
    mitad = longitud // 2
    
    if longitud % 2 != 0:
        
        return texto[mitad]
    else:
        
        return texto[mitad - 1 : mitad + 1]

print(f"test -> {extraer_centro('test')}")       
print(f"testing -> {extraer_centro('testing')}") 
print(f"middle -> {extraer_centro('middle')}")   
print(f"A -> {extraer_centro('A')}")             