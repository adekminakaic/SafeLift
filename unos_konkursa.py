from konekcija import konektuj_se

def procesuiraj_unos_konkursa(firma_id, pozicija, plata):
    if len(pozicija.strip()) < 3:
        return False, "Greška: Pozicija mora imati bar 3 slova."
    
    """
    Upisuje novi oglas u tabelu Konkursi.
    """
    veza = konektuj_se()
    if veza:
        try:
            kursor = veza.cursor()
            # Nazivi kolona prema tvojoj SQL slici: naziv_pozicije, plata_iznos, firma_id
            sql = """INSERT INTO Konkursi (naziv_pozicije, plata_iznos, firma_id) 
                     VALUES (%s, %s, %s)"""
            
            vrijednosti = (pozicija.strip(), plata, firma_id)
            
            kursor.execute(sql, vrijednosti)
            veza.commit()
            return True, f"✅ Oglas za poziciju '{pozicija}' je uspješno objavljen!"
        except Exception as e:
            return False, f"❌ Greška pri objavi konkursa: {e}"
        finally:
            veza.close()
    return False, "❌ Nema konekcije sa bazom."