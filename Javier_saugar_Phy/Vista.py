from colorama import Fore,Style
from Helpers import mensajeError, mensajeInfo
#--------------------Vistas Menu
def sysoMenu():
    print("MENU---------------")
    print("1ª Mostrar Coches leidos (CSV)")
    print("2º Guardar de Csv a OBJ")
    print("3º Mostrar coches leidos (OBJ)")
    print("4º Guardar de OBJ a BD")
    print("5º Mostrar coches leidos (BD)")
    print("6º Nuevo Coche (BD)")
    print("7º Buscar coche por matricula (BD)")
    print("8º Borrar coche por matricula (BD)")
    print("9º Modificar coche por matricula (BD)")
    print("10º Dar de Baja usuario")
    print("0º Salir")
    print("-----------------")
#--------------Mostrar  coches
def mostrarCoches(coches):
    print("Coches---------------")
    print("| Marca | Modelo | Anio | Matricula | Caballos | Combustible |")
    for coche in coches:
        if coche is not None:
            print(f"{coche.marca} {coche.modelo} ({coche.anio})  {coche.matricula} - {coche.caballos} CV - {coche.combustible}")
        else:
            mensajeError("Coche no encontrado")

def mostrarCoche(coche):
    if coche is not None:
        print("Coches---------------")
        print("| Marca | Modelo | Anio | Matricula | Caballos | Combustible |")
        print(f"{coche.marca} {coche.modelo} ({coche.anio})  {coche.matricula} - {coche.caballos}CV - {coche.combustible}")
    else:
        mensajeError("Coche no Encontrado")
#-----Login
def mensajeLogin():
    mensajeInfo("Bienvenido al Login App coches de pelicual\n"
                     " Asegurate de tener el Xamppt encendido"
                     " \ny la base de datos importada ")
#------Modificar
def sysoModificar():
    print("Modificar-----------------")
    print("1º Modificar Marca")
    print("2º Modificar Modelo")
    print("3º Modificar Anio")
    print("4º Modificar Caballos")
    print("5º Modificar Combustible")