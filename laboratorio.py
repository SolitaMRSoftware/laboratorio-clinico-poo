from paciente import Paciente
from estudio import Estudio

class Laboratorio():

    def __init__(self):
        self._pacientes = []
        self._estudios = []

    def agregar_paciente(self, paciente):
        if not isinstance(paciente, Paciente):
            raise ValueError("paciente no válido")
        
        if self.buscar_paciente(paciente.obtener_dni()):
            raise ValueError("el paciente ya existe")

        self._pacientes.append(paciente)
        
    def buscar_paciente(self, dni_paciente):
        for p in self._pacientes:
            if dni_paciente == p.obtener_dni():
                return p
            
    def mostrar_pacientes(self):
        laboratorio = f"\nLaboratorio Clínico\n\nPacientes:\n"
        
        for p in self._pacientes:
            laboratorio += f"{p}\n"

        return laboratorio
    

    def agregar_estudio(self, estudio):
        if not isinstance(estudio, Estudio):
             raise ValueError("estudio inválido")
        
        if self.buscar_estudio(estudio.obtener_codigo()):
            raise ValueError("el estudio ya existe")
        
        self._estudios.append(estudio)

    def buscar_estudio(self, codigo_estudio):
        for e in self._estudios:
            if codigo_estudio == e.obtener_codigo():
                return e

    def mostrar_estudios(self):
        estudios = f"Estudios de laboratorio:\n"

        for e in self._estudios:
            estudios += f"{e}\n"

        return estudios

        
    
l = Laboratorio()

paciente_1 = Paciente("Inés Estévez", 23890771)
paciente_2 = Paciente("Juan Benítez", 26800145)
paciente_3 = Paciente("Luis González", 35420197)

estudio_1 = Estudio("PCR para COVID-19", "PCR450")
estudio_2 = Estudio("TSH (función tiroidea)", "TSH120")
estudio_3 = Estudio("Vitamina D", "VIT220")
estudio_4 = Estudio("Ferritina", "FER180")

l.agregar_paciente(paciente_1)
l.agregar_paciente(paciente_2)
l.agregar_paciente(paciente_3)

l.agregar_estudio(estudio_1)
l.agregar_estudio(estudio_2)
l.agregar_estudio(estudio_3)
l.agregar_estudio(estudio_4)

print(l.mostrar_pacientes())
print(l.mostrar_estudios())
    
    