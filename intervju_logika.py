from konekcija import konektuj_se
from bodovanje_intervjua import izracunaj_bodove
def pokreni_safelift_intervju(kandidat_id, konkurs_id, sektor_firme, pozicija):
    """
    Logika koja mijenja Quiz servis. Postavlja pitanja na osnovu sektora 
    i rezultate direktno upisuje u tabelu Kandidati_odgovori.
    """
    
    # DEFINISANJE PITANJA PREMA TVOJIM GRUPAMA
    pitanja = []
    
    if sektor_firme == "Privatni":
        pitanja = [
            "Imate li prethodnog iskustva na sličnim poslovima?",
            "Koliko godina radnog staža imate u ovoj branši?",
            "Koje dodatne vještine posjedujete (npr. rad na kasi, vožnja)?",
            "Da li ste spremni na rad u smjenama?",
            "Kako rješavate stresne situacije sa klijentima?"
        ]
    elif sektor_firme == "Javni":
        pitanja = [
            "Posjedujete li diplomu VSS/SSS odgovarajućeg smjera?",
            "Imate li položen stručni upravni ispit?",
            "Koliko godina iskustva imate u administraciji/upravi?",
            "Poznajete li rad u uredskom poslovanju?",
            "Navedite nivo poznavanja stranog jezika."
        ]
    else: # Grupa 'Drugo' ili ako je sektor nepoznat
        pitanja = [
            "Koje je vaše tačno zanimanje/struka?",
            "Koliko dugo radite tu vrstu posla?",
            "Koja je vaša najveća profesionalna vještina?",
            "Posjedujete li vozačku dozvolu (kategorija)?",
            "Zašto želite raditi baš u ovoj firmi?"
        ]

    print(f"\n--- 📋 SAFELIFT INTERVJU ZA POZICIJU: {pozicija.upper()} ---")
    print("Molimo odgovorite na sljedeća pitanja za poslodavca:\n")

    veza = konektuj_se()
    if veza:
        try:
            kursor = veza.cursor()
            ukupno_bodova = 0
            for p in pitanja:
                print(f"❓ {p}")
                odgovor = input("Vaš odgovor: ").strip()
                trenutni_bodovi = izracunaj_bodove(p, odgovor, pozicija)
# SQL upit koji koristi tačne nazive kolona sa tvoje slike 20
                sql = """INSERT INTO Kandidati_odgovori 
                        (kandidat_id, konkurs_id, pitanje_tekst, odgovor_kandidata) 
                        VALUES (%s, %s, %s, %s)"""

# Slanje 5 parametara (dodali smo i konkurs_id i vjestina_id da popunimo sve NOT NULL kolone)
# Linija 53 i 54 - pazi da nema viška zareza ili razmaka
                vrijednosti = (kandidat_id, konkurs_id, konkurs_id, p, odgovor)
                
                # Linija 56
                kursor.execute(sql, vrijednosti)
                # Ako je odgovor prazan, stavi "Nije navedeno"
                if not odgovor:
                    odgovor = "Nije navedeno"
            sql_update_bodova = "UPDATE Prijave SET bodovi_match = %s WHERE kandidat_id = %s AND konkurs_id = %s"
            kursor.execute(sql_update_bodova, (ukupno_bodova, kandidat_id, konkurs_id))
            veza.commit()
# --- Unutar funkcije u intervju_logika.py ---

            print("\n✅ Vaš profil je uspješno ažuriran i proslijeđen firmi!")
            return True
        except Exception as e:
            print(f"❌ Greška pri upisu odgovora: {e}")
            return False
        finally:
            veza.close()
    return False