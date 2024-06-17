class Persona():
    """En esta clase se crea un objeto persona para poder guardar los 
    datos del usuario en cada partida que juegue en el juego"""
    def __init__(self,tema,email,date,dif,resp,punt,gen):
        self._email = email
        self.date = date
        self.tem = tema
        self.dif = dif
        self.cant = resp
        self.puntaje = punt
        self.gen = gen
    @property  
    def email(self):
        return self._email  
    
    @email.setter    
    def email(self, mail):
        self._email = mail
    
    def __str__(self) :
        return (f"Su nombre es {self.email} y su puntaje fue {self.puntaje}")