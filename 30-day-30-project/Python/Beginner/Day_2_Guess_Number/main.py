# Day 2: Guess Number Game - Complete Code
# Bahasa: Python
# Tingkat: Beginner
# Waktu: 30-45 menit

import random

def guess_number_game():
    """
    Game di mana user menebak angka random 1-100
    Program memberikan hint: "lebih besar" atau "lebih kecil"
    """
    
    print("=" * 50)
    print("       🎮 TEBAK ANGKA GAME 🎮")
    print("=" * 50)
    print("Saya sudah memilih angka antara 1-100")
    print("Bisakah Anda menebaknya?")
    print()
    
    # Step 1: Generate random number
    angka_rahasia = random.randint(1, 100)  # Random integer dari 1-100
    attempts = 0
    max_attempts = 10
    
    # Step 2: Main game loop
    while attempts < max_attempts:
        attempts += 1
        
        # Input user
        while True:
            try:
                tebakan = int(input(f"Tebakan #{attempts}/{max_attempts}: "))
                
                # Validasi range
                if tebakan < 1 or tebakan > 100:
                    print("❌ Angka harus antara 1-100!")
                    continue
                
                break
            except ValueError:
                print("❌ Input tidak valid! Masukkan angka.")
        
        # Step 3: Check tebakan
        if tebakan == angka_rahasia:
            print()
            print("=" * 50)
            print(f"✅ BENAR! Angkanya adalah {angka_rahasia}")
            print(f"🏆 Anda menang dalam {attempts} percobaan!")
            print("=" * 50)
            return True  # Return True = menang
        
        elif tebakan < angka_rahasia:
            print(f"📈 Angka yang Anda tebak TERLALU KECIL!")
            print(f"   Sisa kesempatan: {max_attempts - attempts}")
            print()
        
        else:  # tebakan > angka_rahasia
            print(f"📉 Angka yang Anda tebak TERLALU BESAR!")
            print(f"   Sisa kesempatan: {max_attempts - attempts}")
            print()
    
    # Step 4: Game Over
    print()
    print("=" * 50)
    print(f"❌ GAME OVER! Angka yang benar adalah {angka_rahasia}")
    print("=" * 50)
    return False  # Return False = kalah


def main():
    """Main program dengan menu"""
    
    while True:
        hasil = guess_number_game()
        print()
        
        # Tanya main lagi?
        while True:
            main_lagi = input("Main lagi? (y/n): ").lower()
            if main_lagi in ['y', 'n']:
                break
            print("Jawab dengan 'y' atau 'n'")
        
        if main_lagi == 'n':
            print("\nTerima kasih sudah bermain! 👋")
            break
        
        print("\n")


# Run program
if __name__ == "__main__":
    main()
