import pickle
from Helpers import confirmacion, mensajeExisto, mensajeError, pideNumero, pideDato
from ConexionBD import *
from Coche import Coche
from Vista import sysoModificar
#----------------leer csv
def leerCsvCoches():
    coches = []
    try:
        with open("Coches.csv", "r", encoding="utf-8") as fichero:
            next(fichero)
            for linea in fichero:
                fila = linea.strip().split(",")
                coche = Coche(
                    matricula=fila[0],
                    modelo=fila[1],
                    marca=fila[2],
                    anio=int(fila[3]),
                    caballos=int(fila[4]),
                    combustible=fila[5]
                )
                coches.append(coche)
            mensajeExisto("CSV leido con exito")
    except FileNotFoundError:
        mensajeError("No existe el archivo Coches.csv")
    except Exception as e:
       mensajeError("Error Leer Csv: "+str(e))
    return coches
#------------------escribir fich obj
def guardarCochesObj(coches):
    try:
        with open("Coches.dat","wb") as file:
            for coche in coches:
                pickle.dump(coche, file)
            mensajeExisto("Coches guardados correctamente")
    except Exception as e:
        mensajeError("Error: "+str(e))
#--------- Leer fich OBJ
def leerCochesObj():
    coches = []
    try:
        with open('Coches.dat', 'rb') as file:
            while True:
                try:
                    coche = pickle.load(file)
                    coches.append(coche)
                except EOFError:
                    break
            mensajeExisto("OBJ leido con exito")
    except FileNotFoundError:
        mensajeError("El archivo no existe aún.")
    except Exception as e:
        mensajeError("Error leyendo archivo:"+str(e))
    return coches
#--------------Guardar cohces BD
def guardarCochesBD(coches):
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        for coche in coches:
            cursor.execute("SELECT * FROM coche WHERE matricula=%s", (coche.matricula,))
            if cursor.fetchone():
                mensajeError("El coche con matrícula "+coche.matricula+" ya existe,nose guardara.")
                continue
            cursor.execute(
                "INSERT INTO coche VALUES (%s, %s, %s, %s, %s, %s)",
                (coche.matricula, coche.marca, coche.modelo, coche.anio, coche.caballos, coche.combustible)
            )
        conexion.commit()
        cursor.close()
        conexion.close()
        mensajeExisto("Todos los coches guardados correctamente en la BD")
    except Exception as e:
        mensajeError("Error guardando BD: "+str(e))
#-----Nuevo Coche BD
def nuevoCocheBd(coche):
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        query = "INSERT INTO coche VALUES (%s, %s, %s, %s, %s, %s)"
        valores = (
            coche.matricula,
            coche.marca,
            coche.modelo,
            coche.anio,
            coche.caballos,
            coche.combustible
        )
        cursor.execute(query, valores)
        conexion.commit()
        mensajeExisto("Coche "+coche.matricula+" guardado correctamente en la BD")
        cursor.close()
        conexion.close()
    except mysql.connector.Error as e:
        mensajeError("Error guardando coche en la BD: "+str(e))
#-----------Leer Coches BD
def leerCochesBd():
    lista_coches = []
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("SELECT * FROM coche")
        resultados = cursor.fetchall()
        for fila in resultados:
            coche = Coche(
                matricula=fila[0],
                marca=fila[1],
                modelo=fila[2],
                anio=fila[3],
                caballos=fila[4],
                combustible=fila[5]
            )
            lista_coches.append(coche)
            cursor.close()
            conexion.close()
        mensajeExisto("BD leida Con exito")
    except mysql.connector.Error as e:
        mensajeError("Error buscar coches en la BD: "+str(e))
    return lista_coches

#--------Buscar coche BD
def buscarCocheBD(matricula):
    try:
        conexion = conectar()
        cursor = conexion.cursor()
        query = "SELECT * FROM coche WHERE matricula = %s"
        cursor.execute(query, (matricula,))
        resultado = cursor.fetchone()
        coche = None
        if resultado:
            coche = Coche(
                matricula=resultado[0],
                marca=resultado[1],
                modelo=resultado[2],
                anio=resultado[3],
                caballos=resultado[4],
                combustible=resultado[5]
            )
        cursor.close()
        conexion.close()
        return coche
    except mysql.connector.Error as e:
        mensajeError("Error buscando coche en la BD: "+str(e))
        return None

#-----Borrar coche BD
def borrarCocheBD(matricula):
    try:
        coche = buscarCocheBD(matricula)
        if coche is None:
            mensajeError("No existe un coche con esa matrícula.")
            return
        if not confirmacion("¿Desea eliminar el coche con matrícula "+matricula+"?"):
            mensajeError("Operación cancelada.")
            return
        conexion = conectar()
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM coche WHERE matricula = %s", (matricula,))
        conexion.commit()
        mensajeExisto("Coche "+matricula+" eliminado correctamente.")
        cursor.close()
        conexion.close()
    except Exception as e:
        mensajeError("Error borrando coche: "+ str(e))
#---------------Modificar Coche BD
def modificarCocheBD(coche):
    try:
        if coche is not None:
            conexion = conectar()
            cursor = conexion.cursor()
            query = "UPDATE coche SET marca = %s, modelo = %s, anio = %s, caballos = %s,combustible = %s WHERE matricula = %s";
            cursor.execute(query, (
                coche.marca,
                coche.modelo,
                coche.anio,
                coche.caballos,
                coche.combustible,
                coche.matricula
            ))
            conexion.commit()
            mensajeExisto("Coche "+coche.matricula+" modificado correctamente.")
            cursor.close()
            conexion.close()
    except Exception as e:
        mensajeError("Error modificar coche en la BD: "+str(e))
