import mysql.connector

try:
    conexion = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="tarea_conexiones"
    )

    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM estudiantes")
    resultados = cursor.fetchall()

    for fila in resultados:
        print(fila)

    cursor.close()
    conexion.close()

except mysql.connector.Error as error:
    print("Error:", error)