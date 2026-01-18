from CocheDao import *
from UsuarioDao import eliminarUsuario
from Helpers import *
from Vista import *
from UsuarioDao import compruebaLogin,nuevoUsuario
#------------------------------------------Login
def login():
    mensajeLogin()
    usuario, contrasena = pideLogin()

    if compruebaLogin(usuario, contrasena):
        mensajeExisto("Conectado al servicio")
        menu()
    else:
        mensajeError("Login incorrecto")
        if not confirmacion("Desea Crear Un nuevo usuario?"):
            mensajeError("Vuelva intentalo de nuevo")
            return login()
        else:
            print("introduzaca los nuevos datos")
            nuevoUsu, nuevaContrasena = pideLogin()
            nuevoUsuario(nuevoUsu, nuevaContrasena)
            return login()
#--------------------------------------------------Menu
def menu():
    opcion = -1
    while opcion != 0:
        sysoMenu()
        opcion = pideNumero("Introduza un opcion: ")
        menuSwitch(opcion)

def menuSwitch(opcion):
    opcion = int(opcion)
    match opcion:
        case 1:
           mostrarCoches(leerCsvCoches())
        case 2:
            guardarCochesObj(leerCsvCoches())
        case 3:
           mostrarCoches(leerCochesObj())
        case 4:
            guardarCochesBD(leerCochesObj())
        case 5:
            mostrarCoches(leerCochesBd())
        case 6:
            nuevoCocheBd(datosNuevoCoche())
        case 7:
            mostrarCoche(buscarCocheBD(pideDato("Introduzaca la matricula a buscar: ")))
        case 8:
            borrarCocheBD(pideDato("Introduzaca la matricula a borrar: "))
        case 9:
           modificarCocheBD(modificarCoche())
        case 10:
           eliminarUsuario(pideDato("Introduzca el nombre del usuario a eliminar: "))
        case 0:
            mensajeInfo("Saliendo ...")
        case _:
            mensajeError("Opcion invalida")
#--------------------------Modificar Coche OPCIONES
def modificarCoche():
    try:
        cocheModificar = buscarCocheBD(pideDato("Introduzca la matricula del coche a modificar: "))
        if  cocheModificar is not None:
            sysoModificar()
            opcionMod = int(pideNumero("Introduzca la opcion de modificar: "))
            match(opcionMod):
               case 1:
                   cocheModificar.setMarca(pideDato("Introduzca la marca del coche a modificar: "))
               case 2:
                   cocheModificar.setModelo(pideDato("Introduzca la modelo del coche a modificar: "))
               case 3:
                   cocheModificar.setAnio(pideDato("Introduzca la anio del coche a modificar: "))
               case 4:
                   cocheModificar.setCaballos(pideDato("Introduzca la caballos: "))
               case 5:
                    cocheModificar.setCombustible(pideDato("Introduzca la combustible a modificar: "))
               case _:
                   mensajeError("Opcion invalida")
        else:
            mensajeError("Coche no encontrado")
    except Exception as e:
        mensajeError("Error Datos Modificar: "+str(e))
    return  cocheModificar
