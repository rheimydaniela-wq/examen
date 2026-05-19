def iniciar_sesion():
    usuario_correcto = "admin"
    contraseña_correcta = "admin123"
    
    usuario = input("Ingrese su usuario: ") 
    contraseña = input("Ingrese su contraseña: ")
    
    if usuario == usuario_correcto and contraseña == contraseña_correcta:
        print("Inicio de sesión exitoso. ¡Bienvenido!")
        return True
    else:
        print("Nombre de usuario o contraseña incorrectos.")
        return False    

