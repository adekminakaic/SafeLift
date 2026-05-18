from konekcija import konektuj_se


def procesuiraj_unos_firme(naziv, sektor_firme, lokacija):
    """
    Ova funkcija prima podatke, čisti ih i unosi u bazu.
    Namijenjena je da prima podatke iz bilo kojeg menija (Terminal ili Dropdown).
    """
        # Provjera: Naziv firme mora imati barem 3 karaktera
    if len(naziv.strip()) < 3:
        return False, f"❌ Greška: Naziv {naziv} je prekratak (minimum 3 slova)!"
    
    if len(lokacija.strip()) < 2:
        return False, f"❌ Greška: Naziv lokacije {lokacija} je prekratak!"

    # 1. ČIŠĆENJE (Data Processing)
    cist_naziv = naziv.strip()
    cist_grad = lokacija.strip().capitalize()
    
    # 2. LOGIKA ZA MODE (Kao na tvojoj slici iz bilješki)
    # Javni sektor po defaultu ide na Filter mod
    filter_aktivan = 1 if sektor_firme == "Javni" else 0
    # Magnet je po defaultu isključen dok se ne odabere u interfejsu (ili plati)
    magnet_aktivan = 0 

    # 3. UPIS U BAZU
    veza = konektuj_se()
    if veza:
        try:
            kursor = veza.cursor()
            # Koristimo nazive kolona sa tvoje slike: lokacija, filter_mod_aktivan...
            sql = """INSERT INTO Firme (naziv, sektor_firme, lokacija, filter_mod_aktivan, magnet_mod_aktiviran) 
                     VALUES (%s, %s, %s, %s, %s)"""
            vrijednosti = (cist_naziv, sektor_firme, cist_grad, filter_aktivan, magnet_aktivan)
            
            kursor.execute(sql, vrijednosti)
            veza.commit()
            return True, f"✅ Firma '{cist_naziv}' je uspješno registrovana."
        except Exception as e:
            return False, f"❌ Greška u bazi: {e}"
        finally:
            veza.close()
    return False, "❌ Nema konekcije sa bazom."