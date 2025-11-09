import numpy as np
import matplotlib.pyplot as plt


print("="*70)

print("\nStep 1: Cricket Players with Labels")
print("-"*70)

# Cricket data: [Runs, Strike Rate, Average]
# Label: 1 = GREAT Player, 0 = AVERAGE Player

cricketers = np.array([
    [45, 85, 32],    # Player 1
    [35, 70, 28],    # Player 2
    [40, 80, 32],    # Player 3
    [50, 90, 38],    # Player 4
    [60, 110, 45],   # Player 5
    [70, 120, 50],   # Player 6
    [65, 115, 48],   # Player 7
    [55, 100, 40],   # Player 8
])

labels = np.array([0, 0, 0, 0, 1, 1, 1, 1])  # 0=AVERAGE, 1=GREAT

print("\nCricket Players:")
print("Runs | SR  | Avg | Type")
print("-"*70)
for i in range(len(cricketers)):
    player_type = "GREAT 🌟" if labels[i] == 1 else "AVERAGE"
    print(f"C{i+1}: {cricketers[i][0]:3} | {cricketers[i][1]:3} | {cricketers[i][2]:2} | {player_type}")

print("\n" + "-"*70)
print("Step 2: Separate GREAT from AVERAGE")
print("-"*70)

great = cricketers[labels == 1]
average = cricketers[labels == 0]

print(f"\nGREAT players (4): {len(great)}")
print(f"AVERAGE players (4): {len(average)}")

