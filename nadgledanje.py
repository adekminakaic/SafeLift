from konekcija import konektuj_se
from datetime import datetime, timedelta

def provjeri_48h_garanciju():
    veza = konektuj_se()
    if veza is not None:
        kursor = veza.cursor(dictionary=True)
        #Pronalazak prijave na koje nije odgovoreno duze od 48 sati
        granica = datetime.now() - timedelta(hours=48)
        sql = """SELECT * FROM Prijave WHERE status_odgovora = 'Novo' AND vrijeme_prijave < %s"""
        kursor.execute( sql, (granica,))
        kasnjenje = kursor.fetchall()
        
        for k in kasnjenje:
            id_prijave = k['prijava_id'] #type: ignore
            print(f"ALARM: Firma jos nije odgovorila kandidatu ID: {id_prijave}! (Isteklo 48h)")        
        