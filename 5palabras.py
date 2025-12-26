def spin_words(sentence):
    
    words = sentence.split(" ")
    
    
    new_words = []
    for word in words:
        if len(word) >= 5:
            
            new_words.append(word[::-1])
        else:
            new_words.append(word)
    
    
    return " ".join(new_words)


print(spin_words("Hola a todos"))           # Salida: "Hola a sodot"
print(spin_words("Esto es una prueba"))    # Salida: "Esto es una abeurp"
print(spin_words("Bienvenido"))             # Salida: "odinenvieB"