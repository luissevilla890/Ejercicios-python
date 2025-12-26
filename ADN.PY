def complementar_adn(dna):

    parejas = {
        'A': 'T',
        'T': 'A',
        'C': 'G',
        'G': 'C'
    }
    
    resultado = ""
    
    for base in dna:

        resultado += parejas[base]
        
    return resultado

entrada1 = "ATTGC"
print(f"Entrada: {entrada1} -> Salida: {complementar_adn(entrada1)}")

entrada2 = "GTAT"
print(f"Entrada: {entrada2} -> Salida: {complementar_adn(entrada2)}")
