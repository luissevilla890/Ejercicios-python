def eco_acumulativo(s):
    resultado = []
    
    
    for i, car in enumerate(s):
        
        
        grupo = (car * (i + 1)).capitalize()
        resultado.append(grupo)
    
    
    print("-".join(resultado))


entrada = input("Introduce la cadena: ")
eco_acumulativo(entrada)