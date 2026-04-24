import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from utils.luffy_xor import xor_cipher

STUDENT_ID   = "22672"
FLAG_PATH    = "challenges/luffy/ONEPIECE/East_Blue/Loguetown/Casa_de_Dragon/flag.txt"
ZIP_PATH     = "challenges/luffy/ONEPIECE/Water_7/Franky_House/Casa_de_Luffy/data_c2999b843e58.zip"
ZIP_PASSWORD = "onepiece"

def decrypt_flag():
    hex_val = open(FLAG_PATH).read().strip()
    flag = xor_cipher(bytes.fromhex(hex_val).decode("latin-1"), STUDENT_ID).decode("latin-1")
    print(f"[LUFFY] FLAG: {flag}")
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
            print(f"[LUFFY] Poneglyph: {text}")

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    decrypt_flag()
    extract_poneglyph()
