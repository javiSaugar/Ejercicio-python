from ConexionBD import *
from Helpers import *
#----------------------Login
def compruebaLogin(usuario, contrasena):
    conexion = conectar()
    cursor = conexion.cursor()
    query = "SELECT * FROM usuarios WHERE username=%s AND password=%s"
    cursor.execute(query, (usuario, contrasena))
    resultado = cursor.fetchone()
    cursor.close()
    conexion.close()
    return resultado is not None
#------------------------Nuevo Usuario
def nuevoUsuario(usuario, contrasena):
        try:
            conexion = conectar()
            cursor = conexion.cursor()
            query = "INSERT INTO usuarios (username, password) VALUES (%s, %s)"
            cursor.execute(query, (usuario, contrasena))
            conexion.commit()
            mensajeExisto("Usuario "+usuario+" creado correctamente.")
            cursor.close()
            conexion.close()
        except Exception as e:
            mensajeError("Error creando usuario: "+usuario, e)

#----------------------------Borrar Usuario
def eliminarUsuario(usuario):
   if(confirmacion("¿Esta seguro de eliminar"+usuario+"?")):
        try:
            conexion = conectar()
            cursor = conexion.cursor()
            query = "DELETE FROM usuarios WHERE username = %s"
            cursor.execute(query, (usuario,))
            conexion.commit()
            mensajeExisto("Usuario "+usuario+" eliminado con exito.")
            cursor.close()
            conexion.close()
        except Exception as e:
            mensajeError("Error borrado de usuario "+usuario+"\nERROR:"+e)