# Day 7: Dice Roller Simulator - main.py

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
        'mode': counter.most_common(1)[0][0]
    }


def visualize_frequency(frequency, sides):
    """Create bar chart visualization"""
    print("\nFrequency Distribution:")
    max_freq = max(frequency.values()) if frequency else 1
    
    for i in range(1, sides + 1):
        count = frequency.get(i, 0)
        bar = '█' * count
        print(f"{i}: {bar} ({count})")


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
    print(f"Mode: {stats['mode']}")
    
    visualize_frequency(stats['frequency'], sides)
    print("-" * 50)


if __name__ == "__main__":
    main()
