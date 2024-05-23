class Persona():
    
    def __init__(self,name,email,usuario,date,genero):
        self._email = email
        self._date = date
        self._nom = name
        self.usuario = usuario
        self.genero = genero
 
    
    @property  
    def nom(self):
        return self._nom   
    
    @nom.setter    
    def nom(self, name):
        self._nom = name

    @property  
    def date(self):
        return self._date   
    
    @date.setter    
    def date(self, fec):
        self._date = fec
    
    @property  
    def email(self):
        return self._email  
    
    @email.setter    
    def email(self, mail):
        self._email = mail
    
    def __str__(self) :
        return (f"Su nombre es {self.nom} y su genero es {self.genero}")