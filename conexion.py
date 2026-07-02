import mysql.connector

def obtener_conexion():
    return mysql.connector.connect(
        host="localhost",
        user="admin_app",
        password="1234",
        database="ferreteria_db"
    )