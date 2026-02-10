import mysql.connector

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Mahi@1219",
        database="offerzone_project"
    )
