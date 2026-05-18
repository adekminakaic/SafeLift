def izracunaj_bodove(pitanje, odgovor, pozicija):
    bodovi = 0
    odgovor_lower = odgovor.lower()
    kljucne_rijeci = pozicija.lower().split()
    
    # 1. Bodovanje iskustva (Smart Filter)
    if "iskustva" in pitanje.lower():
        if any(rijec in odgovor_lower for rijec in kljucne_rijeci):
            bodovi += 25
        elif "da" in odgovor_lower or "godin" in odgovor_lower:
            bodovi += 10
            
    # 2. Bodovanje vještina
    elif "vještine" in pitanje.lower():
        if any(rijec in odgovor_lower for rijec in kljucne_rijeci):
            bodovi += 15
            
    # 3. Bonus za detaljnost
    if len(odgovor) > 15:
        bodovi += 5
        
    return bodovi