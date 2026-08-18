# Day 3: Temperature Converter - Complete Code
# Bahasa: Python
# Tingkat: Beginner
# Waktu: 20-30 menit

def celsius_to_fahrenheit(celsius):
    """Convert Celsius ke Fahrenheit"""
    return (celsius * 9/5) + 32


def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit ke Celsius"""
    return (fahrenheit - 32) * 5/9


def celsius_to_kelvin(celsius):
    """Convert Celsius ke Kelvin"""
    return celsius + 273.15


def kelvin_to_celsius(kelvin):
    """Convert Kelvin ke Celsius"""
    return kelvin - 273.15


def fahrenheit_to_kelvin(fahrenheit):
    """Convert Fahrenheit ke Kelvin"""
    celsius = fahrenheit_to_celsius(fahrenheit)
    return celsius_to_kelvin(celsius)


def kelvin_to_fahrenheit(kelvin):
    """Convert Kelvin ke Fahrenheit"""
    celsius = kelvin_to_celsius(kelvin)
    return celsius_to_fahrenheit(celsius)


def display_menu():
    """Tampilkan menu pilihan konversi"""
    print("\n" + "=" * 50)
    print("        🌡️  TEMPERATURE CONVERTER 🌡️")
    print("=" * 50)
    print("\nPilih konversi yang diinginkan:")
    print("1. Celsius → Fahrenheit")
    print("2. Fahrenheit → Celsius")
    print("3. Celsius → Kelvin")
    print("4. Kelvin → Celsius")
    print("5. Fahrenheit → Kelvin")
    print("6. Kelvin → Fahrenheit")
    print("0. Exit")
    print("=" * 50)


def get_temperature_input(unit):
    """Get temperature input dari user dengan validasi"""
    while True:
        try:
            temp = float(input(f"Masukkan suhu dalam {unit}: "))
            
            # Validasi Kelvin (tidak boleh minus)
            if unit == "Kelvin" and temp < -273.15:
                print(f"❌ Kelvin tidak boleh kurang dari -273.15°K!")
                continue
            
            return temp
        except ValueError:
            print("❌ Input tidak valid! Masukkan angka.")


def format_result(value_from, unit_from, value_to, unit_to):
    """Format hasil konversi dengan nice output"""
    print()
    print("-" * 50)
    print(f"✅ {value_from}°{unit_from} = {value_to:.2f}°{unit_to}")
    print("-" * 50)


def main():
    """Main program"""
    
    while True:
        display_menu()
        
        pilihan = input("\nMasukkan pilihan (0-6): ").strip()
        
        if pilihan == "0":
            print("\nTerima kasih! Sampai jumpa! 👋")
            break
        
        elif pilihan == "1":
            temp = get_temperature_input("Celsius")
            result = celsius_to_fahrenheit(temp)
            format_result(temp, "C", result, "F")
        
        elif pilihan == "2":
            temp = get_temperature_input("Fahrenheit")
            result = fahrenheit_to_celsius(temp)
            format_result(temp, "F", result, "C")
        
        elif pilihan == "3":
            temp = get_temperature_input("Celsius")
            result = celsius_to_kelvin(temp)
            format_result(temp, "C", result, "K")
        
        elif pilihan == "4":
            temp = get_temperature_input("Kelvin")
            result = kelvin_to_celsius(temp)
            format_result(temp, "K", result, "C")
        
        elif pilihan == "5":
            temp = get_temperature_input("Fahrenheit")
            result = fahrenheit_to_kelvin(temp)
            format_result(temp, "F", result, "K")
        
        elif pilihan == "6":
            temp = get_temperature_input("Kelvin")
            result = kelvin_to_fahrenheit(temp)
            format_result(temp, "K", result, "F")
        
        else:
            print("❌ Pilihan tidak valid! Gunakan 0-6.")
        
        # Tanya konversi lagi
        lagi = input("\nKonversi lagi? (y/n): ").lower()
        if lagi != 'y':
            print("\nTerima kasih! Sampai jumpa! 👋")
            break


# Run program
if __name__ == "__main__":
    main()
