class Paciente():
    def __init__(self, nombre, dni):
        
        if not isinstance(nombre, str):
            raise ValueError("nombre inválido")
        
        if not isinstance(dni, int):
            raise ValueError("dni inválido")
        
        if nombre == "":
            raise ValueError("nombre vacío")
        
        if dni == "":
            raise ValueError("dni vacío")

        if dni <=0:
            raise ValueError("dni inválido")
        
        
        self._nombre = nombre
        self._dni = dni


    def obtener_dni(self):
        return self._dni
    
    def __str__(self):
        return f"Nombre: {self._nombre} -  DNI: {self._dni}"
        

p1 = Paciente("Ana", 34520111)
p2 = Paciente("Luis", 27890333)
p3 = Paciente("Ángela", 23450677)

print(p1)
print(p2)
print(p3)