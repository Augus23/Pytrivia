import string

def verificar_datos(nombre,usuario,email):
    """Este modulo recibe los datos que ingresa el usuario y verifica que 
    no tenga cosas que un usuario no deba tener. Por ejemplo, nombre con 
    numeros, o un mail con caracteres que no sean @ o .
    """
    mensaje = ""
    Respuesta= False
    # Validar nombre
    if len(nombre) > 3: # Un nombre no puede tener menos de tres caracteres(creo)
        cumple = lambda nombre: all(c in string.ascii_letters  + " " for c in nombre)
        if not cumple(nombre):
            mensaje += "Su nombre contiene caracteres no validos(@,/,#,2,3,etc)"
    else:
        mensaje = " Su nombre no cumple con el minimo de caracteres(4)"
    
    # Validar usuario
    if len(usuario) < 4 :
        mensaje += " Además, no cumple con el minimo de caracteres para su usuario(4)"
    elif len(usuario) > 10:
        mensaje += " Su usuario supera el tamaño maximo(10)"

    # Validar email
    if len(email) > 7:
        if "@" not in email or "." not in email:
            mensaje+= " Su correo no posee los caracteres requeridos(@,.)"
        
        no_especiales =  lambda email: all(c in string.ascii_letters + string.digits + "@." for c in email)
        
        if not no_especiales(email):
            mensaje += " Su correo contiene caracteres inválidos"
    else:
        mensaje += " Su correo no cumple el minimo de caracteres"
    if len(mensaje) == 0:
        mensaje = "Se ha registrado de forma correcta"
        Respuesta= True
    Resultado= (Respuesta,mensaje)
    return Resultado
