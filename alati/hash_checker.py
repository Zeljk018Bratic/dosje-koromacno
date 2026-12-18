import hashlib
import os

# Točna putanja do tvog HTML fajla (prilagodi ako si ga premjestio)
file_path = r"C:\Users\zeljk\dosje-koromacno\docs\downloads\gradani-odlucuju.html"

# Provjera postoji li fajl
if not os.path.exists(file_path):
    print(f"GREŠKA: Fajl nije pronađen na putanji: {file_path}")
    print("Molim provjeri putanju do fajla u kodu.")
else:
    # Inicijalizacija SHA-256 hash objekta
    sha256_hash = hashlib.sha256()
    
    # Čitanje fajla u blokovima (efikasno i za velike fajlove)
    with open(file_path, "rb") as f:
        for byte_block in iter(lambda: f.read(4096), b""):
            sha256_hash.update(byte_block)
            
    # Ispis rezultata
    hash_result = sha256_hash.hexdigest().upper()
    print("✅ USPJEŠNO IZRAČUNATO!")
    print("--------------------------------------------------")
    print("SHA-256 integritet ove stranice:")
    print(hash_result)
    print("--------------------------------------------------")
    print("Kopiraj gornji niz znakova i zalijepi ga u footer svog HTML fajla.")