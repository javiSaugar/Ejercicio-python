class Coche:
    def __init__(self, matricula, marca, modelo, anio, caballos, combustible):
        self.matricula = matricula
        self.marca = marca
        self.modelo = modelo
        self.anio = anio
        self.caballos = caballos
        self.combustible = combustible

    def setMatricula(self, matricula):
        self.matricula = matricula

    def setMarca(self, marca):
        self.marca = marca

    def setModelo(self, modelo):
        self.modelo = modelo

    def setAnio(self, anio):
        self.anio = anio

    def setCaballos(self, caballos):
        self.caballos = caballos

    def setCombustible(self, combustible):
        self.combustible = combustible

    def getMatricula(self):
        return self.matricula

    def getMarca(self):
        return self.marca

    def getModelo(self):
        return self.modelo

    def getAnio(self):
        return self.anio

    def getCaballos(self):
        return self.caballos

    def getCombustible(self):
        return self.combustible