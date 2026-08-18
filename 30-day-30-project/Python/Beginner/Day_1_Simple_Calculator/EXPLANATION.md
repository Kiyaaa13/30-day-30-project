# Day 1: Simple Calculator - Penjelasan untuk TikTok

## Code yang Ditampilkan
```python
def kalkulator(a, b, operasi):
    if operasi == '+':
        return a + b
    elif operasi == '-':
        return a - b
    elif operasi == '*':
        return a * b
    elif operasi == '/':
        return a / b if b != 0 else "Error: Tidak bisa dibagi 0"
    else:
        return "Operasi tidak valid"

# Main Program
a = float(input("Masukkan angka pertama: "))
b = float(input("Masukkan angka kedua: "))
op = input("Pilih operasi (+, -, *, /): ")

hasil = kalkulator(a, b, op)
print(f"Hasil: {hasil}")
```

## 📌 Poin-Poin Penting untuk Disebutkan
1. **Function Definition**: Cara membuat function yang reusable
2. **Conditional Logic**: Penggunaan `if-elif-else`
3. **Return Statement**: Mengembalikan hasil dari function
4. **Input Handling**: Cara mengambil input dari user
5. **Error Handling**: Menangani pembagian dengan 0

## 🎬 Visual Cues
- Highlight function definition
- Show arrow flow untuk conditional logic
- Pause saat division by zero check

## 🎵 Background Music Suggestion
Upbeat, energetic (royalty-free)
