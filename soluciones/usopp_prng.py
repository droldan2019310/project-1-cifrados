import sys
import os
import random
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

STUDENT_ID   = "22672"
FLAG_PATH    = "challenges/usopp/ONEPIECE/Sabaody_Archipelago/Grove_80/Casa_de_Shakky/flag.txt"
ZIP_PATH     = "challenges/usopp/ONEPIECE/Sabaody_Archipelago/Grove_66/Casa_de_Shakky/data_82c946cbdb75.zip"
ZIP_PASSWORD = "FLAG_165c0ea9e7ebd42d99a4c2d88b278b4c"

def generate_keystream(seed, length):
    random.seed(seed)
    return bytes([random.randint(0, 255) for _ in range(length)])

def decrypt_flag():
    hex_val      = open(FLAG_PATH).read().strip()
    cipher_bytes = bytes.fromhex(hex_val)
    print("[USOPP] Probando semillas (fuerza bruta)...")
    for seed in range(100000):
        keystream = generate_keystream(seed, len(cipher_bytes))
        plaintext = bytes([c ^ k for c, k in zip(cipher_bytes, keystream)])
        if plaintext.startswith(b"FLAG_"):
            print(f"[USOPP] Semilla encontrada: {seed}")
            print(f"[USOPP] FLAG: {plaintext.decode()}")
            return plaintext.decode()
    print("[USOPP] No se encontro la semilla.")

def extract_poneglyph():
    from utils.extract_text_from_image import unzip_file_with_password, extract_text_from_exif, decrypt_text
    zip_dir   = os.path.dirname(ZIP_PATH)
    extracted = unzip_file_with_password(ZIP_PATH, ZIP_PASSWORD, extract_to=zip_dir)
    for fname in extracted:
        img_path   = os.path.join(zip_dir, fname)
        cipher_hex = extract_text_from_exif(img_path)
        if cipher_hex:
            text = decrypt_text(cipher_hex, STUDENT_ID)
            print(f"[USOPP] Poneglyph: {text}")

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    decrypt_flag()
    extract_poneglyph()
