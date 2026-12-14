
import pyodbc


def connect_db():
    try:
        conn = pyodbc.connect(
            'DRIVER={ODBC Driver 17 for SQL Server};'
            'SERVER=DESKTOP-0GH4U2R\\SQLEXPRESS;'
            'DATABASE=TP1_EX3;'
            'Trusted_Connection=yes;'
            'Encrypt=yes;'
            'TrustServerCertificate=yes;'
        )

        return conn

    except Exception as e:
        print("Erreur de connexion :", e)
        return None


def execute_query(query, params=None):

    conn = connect_db()

    if conn is None:
        return None, "Connexion impossible à SQL Server"

    try:
        cursor = conn.cursor()

        if params:
            cursor.execute(query, params)
        else:
            cursor.execute(query)

        if cursor.description:
            columns = [col[0] for col in cursor.description]
            rows = cursor.fetchall()
        else:
            columns = []
            rows = []

        conn.commit()
        conn.close()

        return columns, rows

    except Exception as e:
        conn.rollback()
        conn.close()

        return None, str(e)
