class Estudio():
    def __init__(self, nombre_estudio, codigo):
        
        if not isinstance(nombre_estudio, str):
            raise ValueError("nombre estudio inválido")
        
        if not isinstance(codigo, str):
            raise ValueError("código inválido")
        
        if nombre_estudio == "":
            raise ValueError("nombre de estudio vacío")
        
        if codigo =="":
            raise ValueError("código vacío")
        
        self._nombre_estudio = nombre_estudio
        self._codigo = codigo


    def obtener_codigo(self):
        return self._codigo
    
    def __str__(self):
        return f"Estudio: {self._nombre_estudio} - Código: {self._codigo}"
    

e1 = Estudio("Hemograma", "HEM001")
e2 = Estudio("Glucemia", "GLU-101")
e3 = Estudio("Laboratorio general", "LAB202")
e4 = Estudio("Reacción en Cadena de la Polimerasa", "PCR-A12")

print(e1)
print(e2)
print(e3)
print(e4)