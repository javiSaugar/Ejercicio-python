from Coche import Coche
from colorama import Style,Fore
#------------------------------Pide Datos
def pideNumero(mensaje):
    try:
        opcion = int(input(mensaje))
    except ValueError:
        print("El valor ingresado no es un numero")
        opcion = -1
    return opcion

def pideDato(mensaje):
    return input(mensaje)
#--------------------Confirmación
def confirmacion(mensaje):
    respuesta = input(mensaje + " (1 = Sí / 0 = No): ")
    if respuesta == "1":
        return True
    else:
        return False
#-----------Datos Login
def pideLogin():
    usuario = input("Usuario: ")
    contrasenia = input("contrasenia: ")
    return usuario, contrasenia
#-----------------Crear Nuevo Coche
def datosNuevoCoche():
    return Coche(
        pideDato("Introduzaca la matricula"),
        pideDato("Introduzaca la marca"),
        pideDato("Introduzaca la modelo"),
        pideDato("Introduzaca la anio"),
        pideDato("Introduzaca la caballos"),
        pideDato("Introduzaca la combustible")
                 )
#-----------------Mensajes
def mensajeExisto(mensaje):
    print(mensaje)
def mensajeError(mensaje):
    print(mensaje)
def mensajeInfo(mensaje):
    print(mensaje)