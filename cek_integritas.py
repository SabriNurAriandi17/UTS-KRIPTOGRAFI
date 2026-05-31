import hashlib
import os
import shutil

def hitung_hash(filepath: str, algoritma: str) -> str:
    """Menghitung hash file secara chunk-by-chunk."""
    hash_obj = hashlib.new(algoritma)
    with open(filepath, "rb") as f:
        while True:
            chunk = f.read(8192)
            if not chunk:
                break
            hash_obj.update(chunk)
    return hash_obj.hexdigest()

def main():
    print("PROGRAM PENGECEKAN INTEGRITAS FILE")

    # 1. Input file dari pengguna
    file_path = input("Masukkan path file yang akan dicek: ").strip().strip('"')
    if not os.path.isfile(file_path):
        print("Error: File tidak ditemukan. Pastikan path benar.")
        return

    print("\n[FILE ASLI]")
    md5_asli = hitung_hash(file_path, "md5")
    sha256_asli = hitung_hash(file_path, "sha256")
    print(f"MD5    : {md5_asli}")
    print(f"SHA-256: {sha256_asli}")

    # 2. Simulasi modifikasi (menggunakan salinan agar file asli aman)
    file_mod = file_path + ".simulasi_mod"
    shutil.copy2(file_path, file_mod)

    with open(file_mod, "ab") as f:
        f.write(b"\n[DATA MODIFIKASI] Baris ini ditambahkan untuk simulasi.")

    print("\n[FILE SETELAH DIMODIFIKASI]")
    md5_mod = hitung_hash(file_mod, "md5")
    sha256_mod = hitung_hash(file_mod, "sha256")
    print(f"MD5    : {md5_mod}")
    print(f"SHA-256: {sha256_mod}")

    # 3. Perbandingan perubahan
    print("\n[HASIL PERBANDINGAN]")
    print(f"MD5    : {'BERUBAH' if md5_asli != md5_mod else 'TIDAK BERUBAH'}")
    print(f"SHA-256: {'BERUBAH' if sha256_asli != sha256_mod else 'TIDAK BERUBAH'}")

    # Bersihkan file simulasi
    if os.path.exists(file_mod):
        os.remove(file_mod)
    print("\nFile simulasi telah dibersihkan. File asli tetap utuh.")

if __name__ == "__main__":
    main()