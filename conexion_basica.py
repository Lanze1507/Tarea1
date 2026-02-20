import mysql.connector

try:
    conexion = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="tarea_conexiones"
    )

    if conexion.is_connected():
        print("Conexion exitosa a la base de datos")

    conexion.close()

except mysql.connector.Error as error:
    print("Error al conectar:", error)