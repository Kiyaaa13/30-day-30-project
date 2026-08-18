# Day 1: Simple Calculator - Complete Code
# Bahasa: Python
# Tingkat: Beginner
# Waktu: 30-45 menit

def kalkulator(a, b, operasi):
    """
    Fungsi untuk melakukan operasi matematika sederhana
    
    Parameters:
    a (float): Angka pertama
    b (float): Angka kedua
    operasi (str): Operator (+, -, *, /)
    
    Returns:
    float atau str: Hasil kalkulasi atau pesan error
    """
    
    if operasi == '+':
        return a + b
    elif operasi == '-':
        return a - b
    elif operasi == '*':
        return a * b
    elif operasi == '/':
        # Cek pembagian dengan 0
        if b == 0:
            return "Error: Tidak bisa dibagi 0!"
        else:
            return a / b
    else:
        return "Error: Operasi tidak valid. Gunakan +, -, *, atau /"


def main():
    """Fungsi utama untuk menjalankan program"""
    
    print("=" * 40)
    print("        KALKULATOR SEDERHANA")
    print("=" * 40)
    print()
    
    # Step 1: Input angka pertama
    while True:
        try:
            angka1 = float(input("Masukkan angka pertama: "))
            break
        except ValueError:
            print("❌ Input tidak valid! Silakan masukkan angka.")
    
    # Step 2: Input operasi
    print("\nOperasi yang tersedia: +, -, *, /")
    while True:
        operasi = input("Pilih operasi: ")
        if operasi in ['+', '-', '*', '/']:
            break
        else:
            print("❌ Operasi tidak valid! Gunakan +, -, *, atau /")
    
    # Step 3: Input angka kedua
    while True:
        try:
            angka2 = float(input("Masukkan angka kedua: "))
            break
        except ValueError:
            print("❌ Input tidak valid! Silakan masukkan angka.")
    
    # Step 4: Hitung hasil
    hasil = kalkulator(angka1, angka2, operasi)
    
    # Step 5: Tampilkan hasil
    print()
    print("-" * 40)
    print(f"📊 Hasil: {angka1} {operasi} {angka2} = {hasil}")
    print("-" * 40)
    print()


# Jalankan program
if __name__ == "__main__":
    main()
    
    # Tanya apakah user ingin menghitung lagi
    while True:
        lagi = input("Hitung lagi? (y/n): ").lower()
        if lagi == 'y':
            print("\n")
            main()
        elif lagi == 'n':
            print("\nTerima kasih! Sampai jumpa! 👋")
            break
        else:
            print("Jawab dengan 'y' atau 'n'")
