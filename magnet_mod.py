from konekcija import konektuj_se

def magnet_preporuka():
    veza = konektuj_se()
    if veza:
        try:
            kursor = veza.cursor(dictionary=True)
            # SVI NAZIVI MORAJU BITI USKLAĐENI: f.naziv, a ne f.naziv_firme
            sql = """
                SELECT f.naziv, k.naziv_pozicije, k.plata_iznos
                FROM Konkursi k
                JOIN Firme f ON k.firma_id = f.firma_id
                JOIN Pretplate p ON f.firma_id = p.firma_id
                WHERE f.magnet_mod_aktiviran = 1 
                AND p.status_placanja = 'Plaćeno'
                AND k.plata_iznos > 1000
                ORDER BY k.plata_iznos DESC
            """
            kursor.execute(sql)
            rezultati = kursor.fetchall()
            
            if rezultati:
                print("\n🧲 MAGNET PREPORUKE:")
                for r in rezultati:
                    # r['naziv'] mora biti isto kao u SELECT dijelu upita
                    print(f"Firma: {r['naziv']} | Pozicija: {r['naziv_pozicije']} | Plata: {r['plata_iznos']} KM") #type: ignore
            else:
                print("Nema aktivnih Magnet oglasa.")
                
        except Exception as e:
            print(f"Greška u bazi: {e}") # Ovo će ti sad tačno reći ako fali još neka kolona
        finally:
            veza.close()