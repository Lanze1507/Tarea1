import mysql.connector

try:
    conexion = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="tarea_conexiones"
    )

    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS estudiantes (
            id INT AUTO_INCREMENT PRIMARY KEY,
            nombre VARCHAR(50),
            carnet VARCHAR(20) 
                         
        )
    """)

    cursor.execute("INSERT INTO estudiantes (nombre, carnet) VALUES ('Steve', '0909-24-12593')")
    conexion.commit()

    print("Dato insertado correctamente")

    cursor.close()
    conexion.close()

except mysql.connector.Error as error:
    print("Error:", error)