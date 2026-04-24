import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from utils.zoro_rc4 import rc4_decrypt

STUDENT_ID   = "22672"
FLAG_PATH    = "challenges/zoro/ONEPIECE/Water_7/Carpenters_Cafe/Casa_de_Lucci/flag.txt"
ZIP_PATH     = "challenges/zoro/ONEPIECE/Zou/Left_Fore_Leg/Casa_de_Kawamatsu/data_d6c901153e36.zip"
ZIP_PASSWORD = "FLAG_b7556ff6c596d43eadafba06127867d1"

def decrypt_flag():
    hex_val = open(FLAG_PATH).read().strip()
    flag = rc4_decrypt(bytes.fromhex(hex_val), STUDENT_ID).decode("utf-8")
    print(f"[ZORO] FLAG: {flag}")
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
            print(f"[ZORO] Poneglyph: {text}")

if __name__ == "__main__":
    os.chdir(os.path.join(os.path.dirname(__file__), ".."))
    decrypt_flag()
    extract_poneglyph()
