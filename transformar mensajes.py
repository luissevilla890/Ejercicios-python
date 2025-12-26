usuarios = {}

def registrar_user(nombre, password):
    """Registra un usuario si no existe en el diccionario."""
    if nombre in usuarios:
        print("El usuario ya existe")
    else:
        usuarios[nombre] = {
            "password": password,
            "intentos": 0,
            "estado": "activo"
        }
        print("Usuario registrado")

def login(nombre, password_ingresada):
    """Valida el acceso y gestiona los bloqueos por intentos fallidos."""
    if nombre not in usuarios:
        print("Usuario no existe")
        return

    user_data = usuarios[nombre]

    # Verificar si ya está bloqueado
    if user_data["estado"] == "bloqueado":
        print("Acceso denegado")
        return

    # Verificar contraseña
    if user_data["password"] == password_ingresada:
        user_data["intentos"] = 0  # Reiniciar intentos al entrar
        print("Acceso concedido")
    else:
        user_data["intentos"] += 1
        print("Contraseña incorrecta")
        
        # Bloquear si llega a 3 fallos
        if user_data["intentos"] >= 3:
            user_data["estado"] = "bloqueado"
            print("Usuario bloqueado")

def consultar_status(nombre):
    """Muestra el estado actual del usuario."""
    if nombre in usuarios:
        print(f"Estado: {usuarios[nombre]['estado']}")
    else:
        print("Usuario no existe")

# --- SIMULACIÓN DE PRUEBA ---
registrar_user("miriam", "1234")      # Usuario registrado
login("miriam", "1234")           # Usuario no existe
login("Miriam", "1111")               # Contraseña incorrecta (Intento 1)
login("miriam", "2222")               # Contraseña incorrecta (Intento 2)
login("miriam", "3333")               # Contraseña incorrecta (Intento 3) -> Bloqueado
login("miriam", "1234")               # Acceso denegado (Ya está bloqueado)
consultar_status("miriam")            # Estado: bloqueado