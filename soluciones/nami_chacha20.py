import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from utils.nami_chacha import chacha20_decrypt

STUDENT_ID   = "22672"
FLAG_PATH    = "challenges/nami/ONEPIECE/Sabaody_Archipelago/Grove_109/Casa_de_Keimi/flag.txt"
ZIP_PATH     = "challenges/nami/ONEPIECE/Zou/Left_Hind_Leg/Casa_de_Nekomamushi/data_48d8b09e5288.zip"
ZIP_PASSWORD = "FLAG_5744122263d951df817cbe530679c366"

def decrypt_flag():
    hex_val = open(FLAG_PATH).read().strip()
    flag = chacha20_decrypt(bytes.fromhex(hex_val), STUDENT_ID)
    print(f"[NAMI] FLAG: {flag}")
    return flag

def extract_poneglyph():
    from utils.extract_text_from_image import unzip_file_with_password, extract_text_from_exif, decrypt_text
    zip_dir   = os.path.dirname(ZIP_PATH)
    extracted = unzip_file_with_password(ZIP_PATH, ZIP_PASSWORD, extract_to=zip_dir)
    for fname in extracted:
        img_path   = os.path.join(zip_dir, fname)
        cipher_hex = extract_text_from_exif(img_path)
        if cipher_hex:
            text = decrypt_text(cipher_hex, STUDENT_ID)
            print(f"[NAMI] Poneglyph: {text}")

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    decrypt_flag()
    extract_poneglyph()
