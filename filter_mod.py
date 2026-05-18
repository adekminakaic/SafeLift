from konekcija import konektuj_se

def filtriraj_poslove(izabrani_sektor):
    veza = konektuj_se()
    if veza is not None:
        kursor = veza.cursor()
        sql = """SELECT f.naziv, o.pozicija, o.plata, f.grad
        FROM Oglasi o
        JOIN Firme ON o.firma_id = f.id
        WHERE f.sektor = %s"""
        kursor.execute(sql, (izabrani_sektor))
        poslovi = kursor.fetchall()
        veza.close()
        return poslovi