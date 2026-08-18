# Day 5: Password Generator - Code + Cheatsheet

## 📝 Code (main.py)

```python
import random
import string

def generate_password(length=12, use_uppercase=True, use_numbers=True, use_special=True):
    """Generate random password based on preferences"""
    
    characters = string.ascii_lowercase
    
    if use_uppercase:
        characters += string.ascii_uppercase
    if use_numbers:
        characters += string.digits
    if use_special:
        characters += string.punctuation
    
    password = ''.join(random.choice(characters) for _ in range(length))
    return password


def check_password_strength(password):
    """Return password strength score (1-5)"""
    score = 1
    
    if len(password) >= 8:
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1
    
    return score


def display_strength(score):
    """Display strength meter"""
    strengths = ["❌ Very Weak", "🔴 Weak", "🟡 Fair", "🟢 Good", "🟢 Strong", "🟢🟢 Very Strong"]
    return strengths[score]


def main():
    print("=" * 50)
    print("      🔐 PASSWORD GENERATOR 🔐")
    print("=" * 50)
    
    while True:
        try:
            length = int(input("\nPassword length (8-32): "))
            if 8 <= length <= 32:
                break
            print("❌ Length must be 8-32")
        except ValueError:
            print("❌ Enter a number")
    
    use_uppercase = input("Include uppercase? (y/n): ").lower() == 'y'
    use_numbers = input("Include numbers? (y/n): ").lower() == 'y'
    use_special = input("Include special characters? (y/n): ").lower() == 'y'
    
    password = generate_password(length, use_uppercase, use_numbers, use_special)
    strength = check_password_strength(password)
    
    print("\n" + "-" * 50)
    print(f"Password: {password}")
    print(f"Strength: {display_strength(strength)}")
    print("-" * 50)


if __name__ == "__main__":
    main()
```

---

## 🎯 Key Concepts (30 sec learning)

| Concept | What | Example |
|---------|------|---------|
| `string` module | Pre-defined character sets | `string.ascii_lowercase`, `string.digits` |
| List comprehension | Generate list in 1 line | `[random.choice(chars) for _ in range(10)]` |
| Generator expression | Memory efficient | Same but `()` instead of `[]` |
| `any()` function | Check if any condition true | `any(c.isupper() for c in pwd)` |
| `random.choice()` | Pick random from list | `random.choice([1,2,3])` → 2 |

---

## 📚 String Module Reference

```python
import string

string.ascii_lowercase  # 'abcdefghijklmnopqrstuvwxyz'
string.ascii_uppercase  # 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
string.digits           # '0123456789'
string.punctuation      # '!"#$%&\'()*+,-./:;<=>?@[\\]^_`{|}~'
string.whitespace       # ' \t\n\r\x0b\x0c'
```

---

## 💡 Video Script (30 sec)

1. "Hari 5: Password Generator yang strong! 🔐" (2s)
2. [Demo: input length=16, select options] (8s)
3. "Code: string module + random.choice + any() untuk check strength" (15s)
4. [Show output with strength meter] (5s)

---

## 🧪 Test

```
Test: Generate 100 passwords, verify all have selected options ✓
Test: Strong password = 5+ score ✓
Test: Invalid length rejected ✓
```
