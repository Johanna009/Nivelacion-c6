# Guardamos la contraseña correcta
contrasena_sistema = "admin123"

# Pedimos al usuario que ingrese una contraseña
contrasena_ingresada = input("Ingresa la contraseña por favor: ")

# Verificamos si coincide
if contrasena_ingresada == contrasena_correcta:
    print("Acceso permitido.")
else:
    print("Contraseña incorrecta. Acceso denegado.")
