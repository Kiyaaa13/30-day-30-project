# Day 7: Dice Roller Simulator - Code + Cheatsheet

## 📝 Code (main.py)

```python
import random
from collections import Counter

def roll_dice(num_dice=1, sides=6):
    """Roll dice and return list of results"""
    return [random.randint(1, sides) for _ in range(num_dice)]


def calculate_statistics(rolls):
    """Calculate stats from rolls"""
    counter = Counter(rolls)
    
    return {
        'total': sum(rolls),
        'average': sum(rolls) / len(rolls),
        'min': min(rolls),
        'max': max(rolls),
        'frequency': dict(counter),
        'mode': counter.most_common(1)[0][0]  # Most frequent number
    }


def main():
    print("=" * 50)
    print("      🎲 DICE ROLLER SIMULATOR 🎲")
    print("=" * 50)
    
    while True:
        try:
            num_dice = int(input("\nNumber of dice (1-20): "))
            sides = int(input("Number of sides (4, 6, 8, 10, 12, 20): "))
            
            if 1 <= num_dice <= 20 and sides in [4, 6, 8, 10, 12, 20]:
                break
            print("❌ Invalid input range")
        except ValueError:
            print("❌ Enter valid numbers")
    
    # Roll dice
    rolls = roll_dice(num_dice, sides)
    stats = calculate_statistics(rolls)
    
    # Display results
    print("\n" + "-" * 50)
    print(f"🎲 Rolled {num_dice}d{sides}")
    print(f"Results: {rolls}")
    print(f"\nTotal: {stats['total']}")
    print(f"Average: {stats['average']:.2f}")
    print(f"Min: {stats['min']}, Max: {stats['max']}")
    print(f"Mode (most common): {stats['mode']}")
    print(f"Frequency: {stats['frequency']}")
    print("-" * 50)


if __name__ == "__main__":
    main()
```

---

## 🎯 Key Concepts

| Concept | What | Example |
|---------|------|---------|
| `Counter` | Count occurrences | `Counter([1,1,2,3,2])` → {1: 2, 2: 2, 3: 1} |
| `.most_common()` | Get top N items | `counter.most_common(1)` |
| `dict()` | Convert to dictionary | `dict(counter)` |
| List comprehension | Concise list creation | `[roll_dice() for _ in range(10)]` |
| Statistics | Mean, mode, frequency | Use Counter + math |

---

## 📚 Collections Module

```python
from collections import Counter

data = [1, 2, 2, 3, 3, 3, 4]
counter = Counter(data)

counter[3]              # 3 (how many times 3 appears)
counter.most_common(1)  # [(3, 3)] (most common item)
dict(counter)           # {1: 1, 2: 2, 3: 3, 4: 1}
```

---

## 💡 Video Script (30 sec)

1. "Hari 7: Dice Roller dengan Statistics! 🎲" (2s)
2. [Demo: roll 10d6] (5s)
3. "Counter module untuk frequency analysis" (15s)
4. [Show stats output] (8s)

---

## 🧪 Math Check

```
Roll 3d6:
- Results: [2, 5, 4]
- Total: 11 ✓
- Average: 11/3 = 3.67 ✓
- Mode: (appears 1x each) ✓
```
