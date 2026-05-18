from konekcija import konektuj_se

from konekcija import konektuj_se

def azuriraj_transparentni_rejting(firma_id, bonus):
    veza = konektuj_se()
    if veza:
        try:
            kursor = veza.cursor()
            # Povećavamo postojeći rejting za iznos bonusa
            sql = "UPDATE Firme SET transparentnost_rejting = transparentnost_rejting + %s WHERE firma_id = %s"
            kursor.execute(sql, (bonus, firma_id))
            veza.commit()
            return True
        except Exception as e:
            print(f"Greška pri ažuriranju rejtinga: {e}")
        finally:
            veza.close()
    return False

# Nastavak tvoje funkcije sa slike
def procesuiraj_rejting_nagrade(firma_id, vrijeme_odgovora_sati, plata_iznos):
    bonus = 0.0
    razlozi = []
    # 1. Bonus za brzinu (tvoj kod sa slike)
    if vrijeme_odgovora_sati <= 24:
        bonus += 0.5
    elif vrijeme_odgovora_sati <= 48:
        bonus += 0.2
        
    # 2. Bonus za dobru platu (dodajemo ovo)
    if plata_iznos > 2000:
        bonus += 0.3
        
    if bonus > 0:
        uspjeh = azuriraj_transparentni_rejting(firma_id, bonus)
        if uspjeh:
            print(f"✅ Rejting firme (ID: {firma_id}) je povećan za {bonus}!")
    if plata_iznos >= 2000:
        bonus += 0.3
        razlozi.append("Odlična plata (Iznad 2000 KM)")

    if bonus > 0:
        # Pozivamo funkciju za UPDATE (koju trebaš imati u ovom fajlu)
        uspjeh = azuriraj_transparentni_rejting(firma_id, bonus)
        if uspjeh:
            print(f"✅ Bonus dodijeljen: {bonus}. Razlozi: {', '.join(razlozi)}")