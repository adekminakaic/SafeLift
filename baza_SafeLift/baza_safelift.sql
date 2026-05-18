CREATE DATABASE IF NOT EXISTS SafeLift_DB;
USE SafeLift_DB;

CREATE TABLE Firme (firma_id INT AUTO_INCREMENT PRIMARY KEY,
					naziv VARCHAR(100) NOT NULL,
                    sektor_firme ENUM('Javni', 'Privatni') NOT NULL,
                    lokacija VARCHAR(100) NOT NULL,
                    transparentnost_rejting TINYINT DEFAULT 5,
                    magnet_mod_aktiviran TINYINT(1) DEFAULT 0,
                    filter_mod_aktivan TINYINT(1) DEFAULT 0,
                    CONSTRAINT chk_naziv_duzina CHECK (CHAR_LENGTH(naziv) >= 3)
                    ) ENGINE=InnoDB;
                    
CREATE TABLE Konkursi( 
		konkurs_id  INT AUTO_INCREMENT PRIMARY KEY,
        firma_id INT,
        naziv_pozicije VARCHAR(100) NOT NULL,
        plata_iznos DECIMAL(10,2) NOT NULL,
        plata_vidljiva BOOLEAN DEFAULT TRUE,
        datum_objave TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        CONSTRAINT fk_firma FOREIGN KEY(firma_id) REFERENCES Firme(firma_id) ON DELETE CASCADE,
        CONSTRAINT chk_min_plata CHECK (plata_iznos > 1000),
		CONSTRAINT chk_pozicija_duzina CHECK (CHAR_LENGTH(naziv_pozicije) >= 3)
        ) ENGINE=InnoDB;
        
CREATE TABLE Kandidati(
		kandidat_id INT AUTO_INCREMENT PRIMARY KEY,
        ime_prezime VARCHAR(100) NOT NULL,
        email VARCHAR(100) UNIQUE NOT NULL,
        status_aktivnosti TINYTEXT, -- Zaposlen, Trazi posao
        pozicija_za_prijavljivanje TEXT,
        vjestine TEXT
        )  ENGINE=InnoDB;
CREATE TABLE SafeResults(
		rezultat_id  INT AUTO_INCREMENT PRIMARY KEY,
        konkurs_id INT,
        kandidat_id INT,
        osvojeni_bodovi INT,
        vrije_sekunde INT, -- brzina uradjenog testa ,
        sumnja_na_ai BOOLEAN DEFAULT FALSE,
        admin_biljeska TEXT, -- komentari vidljivi kreatoru
        CONSTRAINT fk_konkurs_res FOREIGN KEY (konkurs_id) REFERENCES Konkursi(konkurs_id) ON DELETE CASCADE,
        CONSTRAINT fk_kandidat_resa FOREIGN KEY (kandidat_id) REFERENCES Kandidati(kandidat_id) ON DELETE CASCADE
        )  ENGINE=InnoDB;
CREATE TABLE Kategorija_posla(
        kategorija_id INT AUTO_INCREMENT PRIMARY KEY,
        naziv_kategorije VARCHAR(100) NOT NULL UNIQUE -- 'Ugostiteljstvo' ,'Gradjevina'..
        ) ENGINE=InnoDB;
-- Pitanja za kandidate prilagodjeno njhovim vjestinama
CREATE TABLE Sposobnosti(
        vjestina_id INT AUTO_INCREMENT PRIMARY KEY,
        kategorija_id INT, -- Poveznica sa Kategorija_posla tabelom
        naziv_vjestine VARCHAR(100) NOT NULL,
        pitanja_za_radnika TEXT NOT NULL,
        CONSTRAINT fk_kategorija_vjestina FOREIGN KEY(kategorija_id) REFERENCES
        Kategorija_posla(kategorija_id) ON DELETE CASCADE
        )ENGINE=InnoDB;

CREATE TABLE Kandidati_odgovori(
        odgovori_id INT AUTO_INCREMENT PRIMARY KEY,
        kandidat_id INT,
        konkurs_id  INT NOT NULL, 
        vjestina_id INT,
        odgovor_text TEXT,
        pitanje_tekst TEXT NOT NULL, -- Koje je pitanje postavljeno
        odgovor_kandidata TEXT NOT NULL,   -- Šta je kandidat odgovorio
        CONSTRAINT fk_kandidat_od FOREIGN KEY(kandidat_id) REFERENCES 
        Kandidati(kandidat_id) ON DELETE CASCADE,
        CONSTRAINT fk_vjestina_odg FOREIGN KEY(vjestina_id) REFERENCES 
        Sposobnosti(vjestina_id) ON DELETE CASCADE
        ) ENGINE=InnoDB;
        
CREATE TABLE Modovi_pristupa(
    mod_id INT AUTO_INCREMENT PRIMARY KEY,
    naziv_moda VARCHAR(100) NOT NULL,
    sektor_pristupa ENUM('Javni', 'Privatni', 'Oba') NOT NULL
    )ENGINE=InnoDB;

INSERT INTO Modovi_pristupa(naziv_moda, sektor_pristupa) values
('Magnet Mod', 'Privatni'),
('Transparentni Mod' , 'Javni'),
('Filter Kandidata', 'Oba');

CREATE TABLE Prijave(
	prijava_id INT AUTO_INCREMENT PRIMARY KEY,
    konkurs_id INT,
    kandidat_id INT,
    vrijeme_prijave TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    vrijeme_odgovora_sati TIMESTAMP NULL,
    status_odgovora ENUM('Novo', 'Kontaktiran' , 'Kasni') DEFAULT 'Novo',
    CONSTRAINT fk_konkurs_prijava FOREIGN KEY(konkurs_id) 
    REFERENCES Konkursi(konkurs_id) ON DELETE CASCADE,
    CONSTRAINT fk_kandidat_prijava FOREIGN KEY(kandidat_id) 
    REFERENCES Kandidati(kandidat_id) ON DELETE CASCADE
    )ENGINE=InnoDB;
                    
CREATE TABLE Zapolenje(
	zaposlenje_id INT AUTO_INCREMENT PRIMARY KEY,
    kandidat_id INT,
    firma_id INT,
    konkurs_id INT,
    datum_pocetka DATE DEFAULT (current_date()),
    CONSTRAINT fk_zaposleni_konkurs FOREIGN KEY(kandidat_id) REFERENCES Konkursi(konkurs_id),
    CONSTRAINT fk_zaposleni_kandidat FOREIGN KEY (konkurs_id) REFERENCES Kandidati(kandidat_id)
    )ENGINE=InnoDB;
    
CREATE TABLE Feedback(
	feedback_id INT AUTO_INCREMENT PRIMARY KEY,
    posiljalac_id INT NOT NULL,
    tip ENUM('Sugestija', 'Prijava ntransparentnosti', 'Tehnički poblem', 'Drugo'),
    poruka TEXT NOT NULL,
    vrijeme_slanja TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status_obrade ENUM('Novo', 'U toku', 'Riješeno') DEFAULT 'Novo',
    CONSTRAINT fk_feedback_kandidat FOREIGN KEY(posiljalac_id) REFERENCES Kandidati(kandidat_id)
    )ENGINE=InnoDB;

CREATE TABLE Paketi(
	paket_id INT AUTO_INCREMENT PRIMARY KEY,
    naziv_paketa ENUM('Magnet Start', 'Magnet Pro', 'Magnet Ultra') UNIQUE NOT NULL,
    cijena DECIMAL(10,2) NOT NULL,
    trajanje_dana INT NOT NULL,
    opis TEXT
    )ENGINE=InnoDB;
INSERT INTO Paketi(naziv_paketa, cijena, trajanje_dana, opis) VALUES
	('Magnet Start',50.00, 30, 'Omogućava isticanje jednog oglasa u Magnet modu'),
    ('Magnet Pro',120.00, 30, 'Do 5 istaknutih oglasa i prioritetno rangiranje u pretrazi'),
    ('Magnet Ultra',300.00, 90, 'Neograničen broj oglasa i pristup bazi filtriranih kandidata');
    
CREATE TABLE Pretplate(
	pretplata_id INT AUTO_INCREMENT PRIMARY KEY,
    paket_id INT NOT NULL,
    firma_id INT NOT NULL,
    sektor_firme ENUM('Javni', 'Privatni') NOT NULL,
    datum_pocetka TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    status_placanja ENUM( 'Na čekanju', 'Plaćeno','Odbijeno') DEFAULT 'Na čekanju',
    CONSTRAINT fk_paket_veza FOREIGN KEY (paket_id) REFERENCES Paketi(paket_id),
    CONSTRAINT kf_firma_pretplata FOREIGN KEY(firma_id) REFERENCES Firme(firma_id),
    CONSTRAINT chk_samo_privatni_sektor CHECK(sektor_firme = 'Privatni')
    )ENGINE=InnoDB;
    



    