import magnet_mod
import transparentni_mod
import nadgledanje 
import unosFirme
from unos_konkursa import procesuiraj_unos_konkursa
from unosFirme import procesuiraj_unos_firme
from intervju_logika import pokreni_safelift_intervju
from konekcija import konektuj_se
import pomocne_funkcije
from nagrade_za_odgovornost import azuriraj_transparentni_rejting

# Nastavak tvoje funkcije sa slike
def procesuiraj_rejting_nagrade(firma_id, vrijeme_odgovora_sati, plata_iznos):
    bonus = 0.0
    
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
from unosFirme import procesuiraj_unos_firme
from magnet_mod import magnet_preporuka

def glavni_meni():
    while True:
        print("\n--- SAFELIFT GLAVNI PANEL ---")
        print("1. Registracija nove firme")
        print("2. Pregled TOP Magnet oglasa")
        print("3. Unesite novi konkurs")
        print("4. Prijava na konkurs")
        print("5. Izlaz ")
        
        izbor = input("Izaberite opciju: ")

        if izbor == "1":
            ime = input("Naziv firme: ")
            lokacija = input("Grad: ")
            print("Izaberite sektor: 1) Javni, 2) Privatni")
            s_izbor = input("Odabir: ")
            sektor_firme = "Javni" if s_izbor == "1" else "Privatni"
            
            uspjeh, poruka = procesuiraj_unos_firme(ime, sektor_firme, lokacija)
            print(poruka)

        elif izbor == "2":
            # Ovo poziva funkciju iz magnet_mod.py koju smo sredili
            magnet_preporuka()

        elif izbor == "3":
            print("\n--- OBJAVA NOVOG KONKURSA ---")
            try:
                f_id = int(input("Unesite ID firme koja objavljuje oglas: "))
                pozicija = input("Naziv radne pozicije: ")
                plata = float(input("Iznos plate (KM): "))
                        
                uspjeh, poruka = procesuiraj_unos_konkursa(f_id, pozicija, plata)
                print(poruka)
                        
                        # Ovdje možeš pozvati tvoj modul za nagrade ako je plata visoka!
                if uspjeh and plata > 2000:
                    from nagrade_za_odgovornost import procesuiraj_rejting_nagrade
                    procesuiraj_rejting_nagrade(f_id, 0, plata) # 0 sati jer je tek objavljeno
                            
            except ValueError:
                    print("❌ Greška: ID i plata moraju biti brojevi!")
        
        # Unutar main.py, opcija za prijavu na konkurs:
        elif izbor == "4":
            print("\n--- PRIJAVA NA KONKURS ---")
            ime = input("Unesite vaše ime i prezime: ")
            email = input("Unesite vaš email: ")
            vjestine = input("Unesite vaše vještine: ")

            veza = konektuj_se()
            if veza:
                kursor = veza.cursor()
                
                # Provjera kandidata - koristimo 'kandidat_id' jer smo vidjeli u bazi da se tako zove
                kursor.execute("SELECT kandidat_id FROM Kandidati WHERE email = %s", (email,))
                rezultat = kursor.fetchone()
                
                if not rezultat:
                    sql_k = "INSERT INTO Kandidati (ime_prezime, email, vjestine) VALUES (%s, %s, %s)"
                    kursor.execute(sql_k, (ime, email, vjestine))
                    veza.commit()
                    kandidat_id = kursor.lastrowid
                    print(f"✔️ Sistem: Kreiran profil za {ime}")
                else:
                    kandidat_id = rezultat[0]#type:ignore
                    print(f"✔️ Sistem: Dobrodošli nazad, {ime}")

                # Odabir firme
                firma_naziv = input("Unesite naziv firme (npr. GS-TNT): ").strip()
                pozicija = input("Unesite poziciju (npr. Python Developer): ").strip()

                from pomocne_funkcije import nadji_detalje_konkursa
                detalji = nadji_detalje_konkursa(firma_naziv, pozicija)

                if detalji:
                    konkurs_id = detalji['konkurs_id'] #type:ignore
                    sektor_firme = detalji['sektor_firme'] #type:ignore

                    print(f"\n🚀 Pokrećemo intervju...")
                    
                    # VAŽNO: Ovdje samo pozivamo funkciju, ona će odraditi ostalo
                    from intervju_logika import pokreni_safelift_intervju
                    pokreni_safelift_intervju(kandidat_id, konkurs_id, sektor_firme, pozicija)
                else:
                    print(f"\n❌ Greška: Ne postoji konkurs za '{pozicija}' u firmi '{firma_naziv}'.")
                
                veza.close()
                        
        elif izbor == "5":
            print("Doviđenja.")
            break
    

                    
        
                        
# Ovdje OBAVEZNO idu dva donja reda: _name_ i "_main_"


# Unutar funkcije glavni_meni() dodaj novu opciju:


if __name__ == "__main__":
    glavni_meni()
