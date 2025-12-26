def transformar_mensaje(mensaje):
   
    palabras = mensaje.split(" ")
    resultado = []

    for palabra in palabras:
        
        if len(palabra) >= 5:
    
            resultado.append(palabra[::-1])
        else:
            
            resultado.append(palabra)

    
    return " ".join(resultado)


entrada = "Hey fellow warriors"
print(f"Entrada: {entrada}")
print(f"Salida:  {transformar_mensaje(entrada)}")