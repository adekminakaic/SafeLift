import mysql.connector

# 1. Povezivanje na tvoju SafeLift_DB bazu
def konektuj_se():
    try:
        veza = mysql.connector.connect(
            host="localhost",
            user="root",          # Tvoje korisničko ime (vjerovatno root)
            password="root1234", # Tvoja lozinka za MySQL
            database="SafeLift_DB"
        )
        return veza
    except mysql.connector.Error as err:
        print(f"Greška pri povezivanju: {err}")
        return None