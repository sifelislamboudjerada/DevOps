
from database import connect_db

conn = connect_db()

if conn:
    print("Connexion réussie !")

    cursor = conn.cursor()
    cursor.execute("SELECT DB_NAME()")

    print("Database :", cursor.fetchone()[0])

    conn.close()
else:
    print("Échec de connexion !")
