import string

def verificar_datos(nombre,usuario,email):
    mensaje = ""


    if len(nombre) > 3: # Un nombre no puede tener menos de tres caracteres(creo)
        ok = lambda s: s.isalpha()
        if not ok:
            mensaje += "Su nombre contiene caracteres no validos(@,/,#,2,3,etc)"
    else:
        mensaje = " Su nombre no cumple con el minimo de caracteres(4)"
    if len(usuario) < 4 :
        mensaje += " Además, no cumple con el minimo de caracteres para su usuario(4)"
    elif len(usuario) > 10:
        mensaje += " Su usuario supera el tamaño maximo"
    if len(email) > 7:
        posibles = ("@",".")
        ok = lambda nombre,car,car2: car in nombre and car2 in nombre
        ok(email,posibles[0],posibles[1])
        if not ok:
            mensaje+= " Su correo no posee los caracteres requeridos(@,.)"
        
        no_especiales = lambda email,posibles: all(c in string.ascii_letters or c in posibles for c in email)
        
        if not no_especiales(email,posibles):
            mensaje += " Su correo contiene caracteres inválidos"
    else:
        mensaje += " Su correo no cumple el minimo de caracteres"
    if len(mensaje) == 0:
        mensaje = "Se ha registrado de forma correcta"
    return mensaje
