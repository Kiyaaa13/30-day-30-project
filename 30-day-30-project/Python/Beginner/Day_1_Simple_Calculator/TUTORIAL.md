# Day 1: Simple Calculator - Detailed Tutorial

## 🎯 Apa yang akan dipelajari?

- ✅ Function definition & parameters
- ✅ Conditional statements (if/elif/else)
- ✅ Input/Output (input(), print())
- ✅ Error handling (try/except)
- ✅ While loops (repeat action)
- ✅ String formatting

---

## 📚 Konsep Kunci Dijelaskan

### 1. **Function Definition**
```python
def kalkulator(a, b, operasi):
    """Docstring - dokumentasi function"""
    # kode di sini
    return hasil
```

**Apa itu function?**
- Blok kode yang dapat digunakan berkali-kali
- Membuat kode lebih rapi dan modular
- `def` = keyword untuk define function
- `return` = keyword untuk mengembalikan nilai

---

### 2. **Parameters vs Arguments**
```python
# Parameter = placeholder di function definition
def kalkulator(a, b, operasi):  # ← a, b, operasi adalah PARAMETERS
    pass

# Arguments = nilai yang dikirim saat memanggil function
hasil = kalkulator(5, 3, '+')   # ← 5, 3, '+' adalah ARGUMENTS
```

---

### 3. **Conditional Logic (if/elif/else)**
```python
if operasi == '+':
    return a + b
elif operasi == '-':
    return a - b
elif operasi == '*':
    return a * b
elif operasi == '/':
    if b == 0:  # Nested if statement
        return "Error!"
    else:
        return a / b
else:
    return "Error: Operasi tidak valid"
```

**Flow:**
- `if` = jika kondisi pertama TRUE
- `elif` = else if, jika kondisi sebelumnya FALSE dan ini TRUE
- `else` = jika semua kondisi FALSE
- Hanya 1 block yang akan dijalankan!

---

### 4. **Try/Except (Error Handling)**
```python
try:
    angka1 = float(input("Masukkan angka: "))
    break  # Keluar dari while loop jika berhasil
except ValueError:
    print("Input tidak valid!")
    # Loop akan dijalankan lagi
```

**Mengapa penting?**
- User bisa input "abc" padahal kita butuh angka
- `ValueError` terjadi jika `float("abc")` dicoba
- Dengan try/except, program tidak crash
- Lebih user-friendly!

---

### 5. **While Loop**
```python
while True:  # Infinite loop sampai ada break
    try:
        angka1 = float(input("Masukkan angka pertama: "))
        break  # Keluar loop jika berhasil
    except ValueError:
        print("❌ Input tidak valid!")
        # Loop dijalankan lagi (start dari `while`)
```

**Kapan dipakai?**
- Repeat action sampai kondisi terpenuhi
- Validasi input dari user
- Menu yang bisa dipilih berkali-kali

---

### 6. **String Formatting**
```python
# Cara 1: Old style (jangan pakai di modern code)
print("Hasil: %d + %d = %d" % (5, 3, 8))

# Cara 2: .format() method
print("Hasil: {} + {} = {}".format(5, 3, 8))

# Cara 3: f-string (RECOMMENDED - Python 3.6+)
hasil = 8
print(f"Hasil: 5 + 3 = {hasil}")  # ← cara terbaik!
```

**f-string adalah modern standard di Python!**

---

## 🔍 Code Walkthrough Line-by-Line

### Part 1: Function Definition
```python
def kalkulator(a, b, operasi):
    """Documentation"""
    if operasi == '+':
        return a + b
    # ... dst
```
- Buat function bernama `kalkulator`
- Terima 3 parameter: `a`, `b`, `operasi`
- Cek operasi dan return hasil

---

### Part 2: Input Validation (Beginner Pattern)
```python
while True:
    try:
        angka1 = float(input("Masukkan angka pertama: "))
        break  # ← PENTING! Break dari loop jika berhasil
    except ValueError:
        print("❌ Input tidak valid!")
        # Loop loop ulang, print error message
```

**Flow:**
1. User input string (misalnya "5")
2. `float("5")` convert ke 5.0 ✅ berhasil
3. `break` stop loop, lanjut ke step berikutnya
4. Jika user input "abc":
   - `float("abc")` → ValueError
   - Print error message
   - Loop dijalankan lagi

---

### Part 3: Choose Operation
```python
print("\nOperasi yang tersedia: +, -, *, /")
while True:
    operasi = input("Pilih operasi: ")
    if operasi in ['+', '-', '*', '/']:  # ← in operator untuk check list
        break
    else:
        print("❌ Operasi tidak valid!")
```

**Mengapa `in`?**
- Check apakah value ada di list
- `operasi in ['+', '-', '*', '/']` = True jika operasi valid
- Lebih clean daripada `if operasi == '+' or operasi == '-' or ...`

---

### Part 4: Calculate & Display
```python
hasil = kalkulator(angka1, angka2, operasi)
print(f"📊 Hasil: {angka1} {operasi} {angka2} = {hasil}")
```

- Call function dengan arguments
- Display result dengan f-string formatting

---

### Part 5: Main Pattern
```python
if __name__ == "__main__":
    main()
```

**Apa ini?**
- `__name__` adalah special variable
- Jika file dijalankan langsung: `__name__ == "__main__"`
- Jika file diimport dari file lain: `__name__` = nama file
- Ini best practice di Python!

---

## 🚀 Cara Menjalankan

### Step 1: Save Code
Simpan kode di file `main.py`

### Step 2: Open Terminal
Buka terminal/command prompt di folder project

### Step 3: Run
```bash
python main.py
```

### Step 4: Test
Coba dengan berbagai input:
- Input normal: `5`, `3`, `+` → `8.0` ✓
- Input invalid: `abc` → Error message, loop ulang ✓
- Operasi invalid: `%` → Error message ✓
- Pembagian 0: `5`, `0`, `/` → Error message ✓

---

## 💡 Common Mistakes & How to Fix

### ❌ Mistake 1: Lupa `break` di try/except
```python
# WRONG
while True:
    try:
        angka = float(input("Angka: "))
        # Lupa break! Loop infinite!
    except ValueError:
        print("Error!")

# CORRECT
while True:
    try:
        angka = float(input("Angka: "))
        break  # ← PENTING!
    except ValueError:
        print("Error!")
```

### ❌ Mistake 2: Tidak handle pembagian 0
```python
# WRONG
elif operasi == '/':
    return a / b  # Akan error jika b = 0!

# CORRECT
elif operasi == '/':
    if b == 0:
        return "Error!"
    else:
        return a / b
```

### ❌ Mistake 3: Comparison operator salah
```python
# WRONG
if operasi = '+':  # ← Single = adalah assignment!
    pass

# CORRECT
if operasi == '+':  # ← Double == adalah comparison!
    pass
```

---

## 🎬 Video Script (45 detik)

**Hook (0-3s):** "Hari ke-1! Bikin Kalkulator dengan Python yang bisa handle error! 🧮"

**Preview (3-8s):** [Show calculator running with 5 + 3 = 8.0]

**Code Explanation (8-28s):**
- "Function definition untuk modular code"
- "Try/except untuk handle invalid input"
- "If/elif untuk berbagai operasi"
- "While loop untuk repeat action"

**Demo (28-43s):** [Show testing: valid input, invalid input, division by zero]

**CTA (43-45s):** "Code di GitHub bio! Follow untuk Day 2! 👇"

---

## 📚 Concepts Hierarchy (Belajar dalam urutan ini)

1. ✅ **Basic**: Function, parameters, return
2. ✅ **Basic+**: If/elif/else, comparison operators
3. ✅ **Intermediate**: Try/except error handling
4. ✅ **Intermediate+**: While loops, input validation
5. ✅ **Python Specific**: f-string, `__name__ == "__main__"`

---

## 🎯 Learning Objectives (Harusnya Anda bisa)

Setelah selesai Day 1, Anda harusnya bisa:
- [ ] Membuat dan memanggil function dengan parameters
- [ ] Menggunakan if/elif/else untuk conditional logic
- [ ] Menangani ValueError dengan try/except
- [ ] Membuat loop yang validate user input
- [ ] Menggunakan f-string untuk format output
- [ ] Menjalankan Python file dari terminal

---

## 🔗 Resources untuk Deeper Learning

- [Python Functions (W3Schools)](https://www.w3schools.com/python/python_functions.asp)
- [Python Try Except (W3Schools)](https://www.w3schools.com/python/python_try_except.asp)
- [Python Loops (W3Schools)](https://www.w3schools.com/python/python_while_loops.asp)
- [f-strings (Real Python)](https://realpython.com/python-f-strings/)

---

## 🧪 Test Cases Untuk Verify Code

Sebelum bikin video, test dengan ini:

```
Test 1: Normal Addition
Input: 5, +, 3
Expected: 8.0
✓ Pass

Test 2: Division by Zero
Input: 10, /, 0
Expected: Error message
✓ Pass

Test 3: Invalid Operator
Input: 5, %, 3
Expected: Error message
✓ Pass

Test 4: Invalid Number Input
Input: "abc", (retry), 5, +, 3
Expected: Error message, then 8.0
✓ Pass

Test 5: Repeat Operation
After first calculation, input 'y'
Expected: Menu appears again
✓ Pass
```

---

Siap untuk Day 2? 🚀 Konsep di Day 1 sudah cukup untuk memahami project lainnya!
