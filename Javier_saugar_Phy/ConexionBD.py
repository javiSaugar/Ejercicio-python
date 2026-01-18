import mysql.connector
#--------------Conecion con la BD
def conectar():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="coches"
    )
