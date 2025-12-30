def likes(nombres):
    n = len(nombres)
    
    if n == 0:
        return "A nadie le gusta esto"
    elif n == 1:
        return f"{nombres[0]} le gusta esto"
    elif n == 2:
        return f"{nombres[0]} y {nombres[1]} le gusta esto"
    elif n == 3:
        return f"{nombres[0]}, {nombres[1]} y {nombres[2]} le gusta esto"
    else:
        
        return f"{nombres[0]}, {nombres[1]} y {n - 2} a otros les gusta esto"

# Ejemplos de los nombres para la prueba final:
print(likes([]))                                # A Nadie le gusto esto
print(likes(["Jesus"]))                         # A Jesus le gusta esto
print(likes(["Luis", "isam"]))                 # A Luis y isam le gusta esto
print(likes(["Isam", "Ana", "Mateo"]))          # A Isam, Ana y Mateo le gusta esto
print(likes(["Miriam", "Luis", "Mateo", "isam"]))  # A Miriam, Luis y 2 personas mas les gusta esto