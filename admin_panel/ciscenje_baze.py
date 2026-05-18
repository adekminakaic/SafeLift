import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# Tek onda ide tvoj import
from konekcija import konektuj_se
from konekcija import konektuj_se

def ocisti_cijelu_bazu():
    """BRIŠE SVE: Firme, Konkurse i Prijave. Koristiti samo za reset testiranja!"""
    veza = konektuj_se()
    if veza:
        try:
            kursor = veza.cursor()
            # Redoslijed je bitan ako nemaš CASCADE, ali pošto imaš, 
            # brisanjem Firmi brišeš sve. Ipak, idemo sigurno:
            kursor.execute("DELETE FROM Kandidati_odgovori")
            kursor.execute("DELETE FROM Konkursi")
            kursor.execute("DELETE FROM Firme")
            
            veza.commit()
            print("✨ Baza je potpuno očišćena. Sada je 'prazan list' za prave podatke.")
        except Exception as e:
            veza.rollback()
            print(f"❌ Greška pri čišćenju: {e}")
        finally:
            veza.close()

def obrisi_firmu_po_nazivu(ime_firme):
    """Briše samo jednu firmu i sve njene oglase. Ovo ostaje kao admin alat."""
    veza = konektuj_se()
    if veza:
        try:
            kursor = veza.cursor()
            sql = "DELETE FROM Firme WHERE naziv = %s"
            kursor.execute(sql, (ime_firme.strip(),))
            veza.commit()
            
            if kursor.rowcount > 0:
                print(f"✅ Firma '{ime_firme}' i svi povezani podaci su uklonjeni.")
            else:
                print(f"❓ Firma '{ime_firme}' nije pronađena.")
        except Exception as e:
            veza.rollback()
            print(f"❌ Greška: {e}")
        finally:
            veza.close()

# Ovdje odlučuješ šta se dešava kad POKRENEŠ ovaj fajl direktno
if __name__ == "__main__":
    # SADA: Samo pozovi čišćenje baze da uneseš nove podatke
    # Kad uneseš prave podatke, ovu liniju možeš zakomentarisati (dodati # ispred nje)
    print("🚀 Pokrećem administratorsko čišćenje...")
    ocisti_cijelu_bazu()