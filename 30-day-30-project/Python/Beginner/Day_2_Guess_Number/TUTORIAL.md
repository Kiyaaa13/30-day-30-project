# Day 2: Guess Number Game - Detailed Tutorial

## 🎯 Konsep Baru Yang Dipelajari

- ✅ `random` module (import library)
- ✅ `random.randint()` untuk generate angka random
- ✅ Comparison operators (`<`, `>`, `==`)
- ✅ Nested loops (loop dalam loop)
- ✅ Counters dan limit attempts
- ✅ Game logic & flow control

---

## 📚 Konsep Kunci Dijelaskan

### 1. **Import Library - `random` Module**
```python
import random

# Sekarang kita bisa pakai function dari random module
angka = random.randint(1, 100)
```

**Apa itu library/module?**
- Kumpulan pre-written code yang bisa kita gunakan
- Python built-in modules: `random`, `math`, `time`, `os`, dll
- `import` = load module supaya bisa dipakai

**`random.randint(a, b)` artinya:**
- Return random integer antara `a` dan `b` (inclusive)
- `random.randint(1, 100)` = angka random dari 1 sampai 100

---

### 2. **Comparison Operators**
```python
tebakan = 50
angka_rahasia = 75

tebakan == angka_rahasia  # False (5 tidak sama dengan 75)
tebakan < angka_rahasia   # True (50 lebih kecil dari 75)
tebakan > angka_rahasia   # False (50 tidak lebih besar dari 75)
tebakan != angka_rahasia  # True (50 tidak sama dengan 75)
```

**Operators:**
- `==` Equal to (comparison, bukan assignment!)
- `!=` Not equal to
- `<` Less than
- `>` Greater than
- `<=` Less than or equal to
- `>=` Greater than or equal to

---

### 3. **Nested Loops**
```python
while attempts < max_attempts:  # Outer loop
    attempts += 1
    
    while True:  # Inner loop (validasi input)
        try:
            tebakan = int(input("Tebakan: "))
            break  # Break inner loop
        except ValueError:
            print("Error!")
    
    # Di sini inner loop sudah selesai
    if tebakan == angka_rahasia:
        break  # Break outer loop
```

**Flow:**
1. Outer loop iterasi (attempts 1, 2, 3, ...)
2. Inner loop run sampai valid input
3. Check result dan continue outer loop

---

### 4. **Counter Pattern**
```python
attempts = 0  # Mulai dari 0
max_attempts = 10

while attempts < max_attempts:
    attempts += 1  # Increment
    print(f"Percobaan ke-{attempts}")
```

**Mengapa penting?**
- Track berapa kali user sudah mencoba
- Limit attempts supaya game tidak infinite
- Display progress ke user

---

### 5. **Function Return Value**
```python
def guess_number_game():
    # ... game logic ...
    if tebakan == angka_rahasia:
        return True  # Menang
    else:
        return False  # Kalah

# Di main()
hasil = guess_number_game()
if hasil:
    print("Anda menang!")
else:
    print("Anda kalah!")
```

**Return bisa dipakai untuk:**
- Mengembalikan status (True/False)
- Mengembalikan hasil calculation
- Control flow di caller function

---

## 🔍 Code Walkthrough Line-by-Line

### Part 1: Setup Game
```python
angka_rahasia = random.randint(1, 100)  # Generate random
attempts = 0
max_attempts = 10
```

- Generate angka random sekali (di awal game)
- Initialize attempts counter
- Set maximum attempts limit

---

### Part 2: Validasi Input dengan Nested Loop
```python
while True:  # Inner loop: terus loop sampai input valid
    try:
        tebakan = int(input(f"Tebakan #{attempts}: "))
        
        if tebakan < 1 or tebakan > 100:
            print("❌ Angka harus antara 1-100!")
            continue  # Continue inner loop (retry input)
        
        break  # Break inner loop jika input valid
    except ValueError:
        print("❌ Input tidak valid!")
        # Outer loop untuk retry
```

**Why nested?**
- Inner loop: retry input sampai valid
- Outer loop: retry game sampai menang atau kalah

---

### Part 3: Game Logic - Compare Tebakan
```python
if tebakan == angka_rahasia:
    print(f"✅ BENAR! Angkanya adalah {angka_rahasia}")
    print(f"🏆 Anda menang dalam {attempts} percobaan!")
    return True

elif tebakan < angka_rahasia:
    print(f"📈 Angka yang Anda tebak TERLALU KECIL!")
    print(f"   Sisa kesempatan: {max_attempts - attempts}")

else:  # tebakan > angka_rahasia
    print(f"📉 Angka yang Anda tebak TERLALU BESAR!")
```

**Flow:**
- If exact: User menang
- Elif less than: Print "terlalu kecil"
- Else (greater than): Print "terlalu besar"
- Loop continue dengan hint yang diberikan

---

### Part 4: Game Over
```python
# Setelah while loop selesai (attempts >= max_attempts)
print(f"❌ GAME OVER! Angka yang benar adalah {angka_rahasia}")
return False
```

---

## 🚀 Cara Menjalankan

```bash
python main.py
```

## 📝 Contoh Output

```
==================================================
       🎮 TEBAK ANGKA GAME 🎮
==================================================
Saya sudah memilih angka antara 1-100
Bisakah Anda menebaknya?

Tebakan #1/10: 50
📉 Angka yang Anda tebak TERLALU BESAR!
   Sisa kesempatan: 9

Tebakan #2/10: 25
📈 Angka yang Anda tebak TERLALU KECIL!
   Sisa kesempatan: 8

Tebakan #3/10: 37
📉 Angka yang Anda tebak TERLALU BESAR!
   Sisa kesempatan: 7

Tebakan #4/10: 31
✅ BENAR! Angkanya adalah 31
🏆 Anda menang dalam 4 percobaan!
==================================================

Main lagi? (y/n): n

Terima kasih sudah bermain! 👋
```

---

## 💡 Common Mistakes

### ❌ Mistake 1: Generate Random di dalam loop
```python
# WRONG - Generate ulang setiap loop!
while attempts < max_attempts:
    angka_rahasia = random.randint(1, 100)  # ❌
    # User akan bingung, jawaban selalu berubah
    
# CORRECT - Generate SEKALI
angka_rahasia = random.randint(1, 100)
while attempts < max_attempts:
    # Gunakan angka_rahasia yang sama
```

### ❌ Mistake 2: `continue` vs `break` confusion
```python
# WRONG
while True:
    try:
        num = int(input("Angka: "))
        break  # Break inner loop
    except:
        pass  # Tidak print error, terus ulang

# CORRECT
while True:
    try:
        num = int(input("Angka: "))
        break
    except:
        print("Error!")  # Print error untuk user
```

### ❌ Mistake 3: Forget to increment counter
```python
# WRONG
while attempts < max_attempts:
    # Lupa attempts += 1
    # Infinite loop!
    
# CORRECT
while attempts < max_attempts:
    attempts += 1  # ✅
```

---

## 🎬 Video Script (45 detik)

**Hook (0-3s):** "Hari 2! Bikin Game Tebak Angka dengan Python 🎮"

**Preview (3-8s):** [Show quick game: 50 (too big), 25 (too small), 37 (correct!)]

**Code (8-28s):**
- "Import random module"
- "Comparison operators untuk cek jawaban"
- "Nested loops untuk validasi & game logic"
- "Return True/False untuk track hasil"

**Demo (28-43s):** [Show full game with 4-5 attempts]

**CTA (43-45s):** "Day 3 besok! Follow! 👇🎮"

---

## 🧪 Test Cases

```
Test 1: Win Game
Play and guess correctly in 5 attempts
✓ Pass

Test 2: Lose Game  
Fail to guess in 10 attempts
✓ Pass

Test 3: Invalid Input
Input "abc", "xyz", then valid number
✓ Pass

Test 4: Out of Range
Input 0, 101, then valid number
✓ Pass

Test 5: Play Again
Win/lose, then play another game
✓ Pass
```

---

**Key Learning:** Loops, comparisons, dan nested logic = foundation untuk lebih complex games!
