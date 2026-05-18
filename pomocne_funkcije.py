from konekcija import konektuj_se


def nadji_id_kandidata(ime_prezime):
    veza = konektuj_se()
    if veza:
        kursor = veza.cursor()
        kursor.execute("SELECT kandidat_id FROM Kandidati WHERE ime_prezime = %s", (ime_prezime.strip(),))
        rezultat = kursor.fetchone()
        veza.close()
        return rezultat[0] if rezultat else None #type:ignore
    return None

def nadji_detalje_konkursa(naziv, naziv_pozicije):
    """Pronalazi ID konkursa i SEKTOR firme odjednom."""
    veza = konektuj_se()
    if veza:
        kursor = veza.cursor(dictionary=True) # Koristimo dictionary za lakši pristup
        sql = """SELECT k.konkurs_id, f.sektor_firme 
                 FROM Konkursi k 
                 JOIN Firme f ON k.firma_id = f.firma_id 
                 WHERE f.naziv = %s AND k.naziv_pozicije = %s"""
        kursor.execute(sql, (naziv.strip(), naziv_pozicije.strip()))
        rezultat = kursor.fetchone()
        veza.close()
        return rezultat if rezultat else None
    return None