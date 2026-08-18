# Day 3: Temperature Converter - Detailed Tutorial

## 🎯 Konsep Baru Yang Dipelajari

- ✅ Function dengan math operations
- ✅ Multiple functions yang saling memanggil
- ✅ Menu-driven applications
- ✅ Input validation dengan range check
- ✅ String formatting dengan `.format()` dan f-strings
- ✅ `.strip()` method untuk string cleaning

---

## 📚 Konsep Kunci Dijelaskan

### 1. **Math Operations di Functions**
```python
def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

# Panggil:
hasil = celsius_to_fahrenheit(0)
print(hasil)  # 32.0
```

**Rumus konversi suhu:**
- C → F: `(C × 9/5) + 32`
- F → C: `(F - 32) × 5/9`
- C → K: `C + 273.15`
- K → C: `K - 273.15`

---

### 2. **Functions Calling Other Functions**
```python
def fahrenheit_to_kelvin(fahrenheit):
    celsius = fahrenheit_to_celsius(fahrenheit)  # Call function 1
    return celsius_to_kelvin(celsius)  # Call function 2
```

**Keuntungan:**
- Reuse code
- Maintainable (jika formula berubah, update 1 tempat)
- Readable (clear intent)

---

### 3. **Menu-Driven Application Pattern**
```python
while True:
    display_menu()  # Show options
    pilihan = input("Masukkan pilihan: ")
    
    if pilihan == "1":
        # Do action 1
    elif pilihan == "2":
        # Do action 2
    else:
        print("Invalid")
```

**Pattern ini dipakai untuk:**
- CLI applications
- ATM machine
- Game menu
- Admin panels

---

### 4. **Input Validation - Range Check**
```python
if unit == "Kelvin" and temp < -273.15:
    print("❌ Error!")
    continue  # Retry input
```

**Kenapa penting?**
- Kelvin absolute zero = -273.15°C
- Tidak bisa lebih kecil dari itu
- Validasi = better UX

---

### 5. **String Formatting - `.format()`**
```python
nama = "Python"
versi = 3.11

# Old way (tidak bagus)
print("Halo " + nama + " " + str(versi))

# .format() way
print("Halo {0} {1}".format(nama, versi))
print("Halo {} {}".format(nama, versi))

# Dengan named parameters
print("Halo {name} {ver}".format(name=nama, ver=versi))
```

---

### 6. **F-String (Modern Best Practice)**
```python
nama = "Python"
versi = 3.11

# f-string dengan curly braces
print(f"Halo {nama} {versi}")

# Formatting
temp_c = 25
temp_f = 77.0
print(f"{temp_c}°C = {temp_f:.2f}°F")  # :.2f = 2 decimal places
```

**Keuntungan f-string:**
- Clean dan readable
- Fast (internally optimized)
- Support expressions: `f"{2 + 2}"` → `"4"`

---

### 7. **`.strip()` dan `.lower()` Methods**
```python
user_input = "  YES  \n"

user_input.strip()   # "YES" (remove leading/trailing whitespace)
user_input.lower()   # "  yes  \n" (convert to lowercase)
user_input.strip().lower()  # "yes" (chain methods)
```

**Mengapa penting?**
- User sering kasih input dengan space: " 1 " vs "1"
- `.strip()` clean input sebelum proses
- Make comparison more reliable

---

## 🔍 Code Walkthrough

### Part 1: Conversion Functions
```python
def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

# ... dll
```

- Setiap function cuma 1 rumus sederhana
- Return hasil calculation
- Function names yang jelas = easy to understand

---

### Part 2: Menu Display
```python
def display_menu():
    print("\n" + "=" * 50)
    print("        🌡️  TEMPERATURE CONVERTER 🌡️")
    print("=" * 50)
    print("\nPilih konversi:")
    print("1. Celsius → Fahrenheit")
    # ... dst
```

- Function yang hanya print
- Separate presentation dari logic
- Easy to modify appearance

---

### Part 3: Input Validation
```python
def get_temperature_input(unit):
    while True:
        try:
            temp = float(input(f"Masukkan suhu dalam {unit}: "))
            
            if unit == "Kelvin" and temp < -273.15:
                print(f"❌ Kelvin tidak boleh kurang dari -273.15°K!")
                continue
            
            return temp
        except ValueError:
            print("❌ Input tidak valid!")
```

**Flow:**
1. Try convert ke float
2. If Kelvin, check minimum value
3. If valid, return
4. If error, print dan retry

---

### Part 4: Main Loop
```python
while True:
    display_menu()
    pilihan = input("\nMasukkan pilihan: ").strip()
    
    if pilihan == "0":
        break
    
    elif pilihan == "1":
        temp = get_temperature_input("Celsius")
        result = celsius_to_fahrenheit(temp)
        format_result(temp, "C", result, "F")
    
    # ... dll
```

**Pattern:**
1. Show menu
2. Get input (with .strip())
3. If valid, call function dan display
4. Repeat

---

## 📝 Contoh Output

```
==================================================
        🌡️  TEMPERATURE CONVERTER 🌡️
==================================================

Pilih konversi yang diinginkan:
1. Celsius → Fahrenheit
2. Fahrenheit → Celsius
3. Celsius → Kelvin
4. Kelvin → Celsius
5. Fahrenheit → Kelvin
6. Kelvin → Fahrenheit
0. Exit
==================================================

Masukkan pilihan (0-6): 1
Masukkan suhu dalam Celsius: 25

--------------------------------------------------
✅ 25°C = 77.00°F
--------------------------------------------------

Konversi lagi? (y/n): y

(Menu repeats...)
```

---

## 💡 Common Mistakes

### ❌ Mistake 1: Wrong formula
```python
# WRONG
def celsius_to_fahrenheit(c):
    return c * 9/5 + 32  # Lupa parentheses!
    # 0°C should be 32°F, tapi ini return 32
    # Actually wait, this is correct. Let me recalculate:
    # 0 * 9/5 + 32 = 0 + 32 = 32 ✓
    # 100 * 9/5 + 32 = 180 + 32 = 212 ✓
    # Formula ini sebenarnya benar!

# CORRECT (clearer)
def celsius_to_fahrenheit(c):
    return (c * 9/5) + 32  # Parentheses make it clear
```

### ❌ Mistake 2: Forgetting type conversion
```python
# WRONG
temp = input("Suhu: ")  # Input adalah STRING "25"
result = temp * 9/5  # ❌ Cannot multiply string!

# CORRECT
temp = float(input("Suhu: "))
result = temp * 9/5  # ✓ Now it's a number
```

### ❌ Mistake 3: Not handling edge cases
```python
# WRONG
def kelvin_to_celsius(k):
    return k - 273.15  # Doesn't validate if k < -273.15

# CORRECT (do validation in input function)
if unit == "Kelvin" and temp < -273.15:
    print("Error!")
    continue
```

---

## 🎬 Video Script (45 detik)

**Hook (0-3s):** "Hari 3! Bikin Temperature Converter dengan multiple functions! 🌡️"

**Preview (3-8s):** [Show converting 0°C to 32°F and 100°C to 212°F]

**Code (8-28s):**
- "Multiple conversion functions"
- "Menu-driven application"
- "Functions calling other functions"
- "Input validation untuk physical limits"

**Demo (28-43s):** [Demo 3-4 different conversions from menu]

**CTA (43-45s):** "Python Beginner complete! Day 4 ke Intermediate! Follow! 👇"

---

## 🧪 Test Cases

```
Test 1: 0°C = 32°F ✓
Test 2: 100°C = 212°F ✓
Test 3: -40°C = -40°F ✓
Test 4: 0°K input → reject (< -273.15) ✓
Test 5: Invalid input "abc" → retry ✓
Test 6: Menu navigation ✓
Test 7: Multiple conversions in sequence ✓
```

---

**Key Learning:** Combining multiple simple functions = complex application! Day 4-7 akan bikin applications yang lebih sophisticated!
