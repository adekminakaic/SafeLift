from konekcija import konektuj_se

def objavi_javni_rang(konkurs_id):
    veza = konektuj_se()
    
    if veza is not None:
        kursor = veza. cursor(dictionary=True)
        #Prikazivanje bodova -Transparentno
        sql = """SELECT k.ime_prezime, s.osvojeni_bodovi
        FROM SafeResults s
        JOIN Kandidati k ON s.kandidat_id = k.kandidat_id
        WHERE s.konkurs_id = %s
        ORDER BY s.osvojeni_bodovi DESC"""
        kursor.execute(sql, (konkurs_id,))
        rezultati = kursor.fetchall()
        print("\n----REZULTATI KONKURSA----")
        for r in rezultati:
            kandidat = r['ime_prezime'] # type: ignore
            bodovi = r['osovojeni_bodovi'] # type: ignore
            print(f"Kandidat: {kandidat} | Bodovi: {bodovi}")
        veza.close()