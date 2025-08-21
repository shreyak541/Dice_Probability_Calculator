def parse_outcomes(user_input):
    outcomes = set()
    for part in user_input.split(","):
        if "-" in part:  # range like 5-8
            start, end = map(int, part.split("-"))
            outcomes.update(range(start, end + 1))
        else:  # single number
            outcomes.add(int(part))
    return outcomes

def dice_probability(num_dice, sides, desired):
    total_outcomes = sides ** num_dice
    favorable = 0

    def generate(rolls):
        nonlocal favorable # favourable belongs to the outer scope, not local to generate()
        if len(rolls) == num_dice:
            total = sum(rolls)
            if total in desired:
                favorable += 1
            return
        for face in range(1, sides + 1):
            generate(rolls + [face])

    generate([])
    probability = favorable / total_outcomes
    return probability, total_outcomes

print("                 Dice Probability Calculator                ")
print("------------------------------------------------------------")
num_dice = int(input("\nEnter number of dice: "))
sides = int(input("Enter number of sides per dice: "))
user_input = input("Enter desired outcomes (e.g., 7 or 5-8 or 2,4,6): ")

desired = parse_outcomes(user_input)

prob, total = dice_probability(num_dice, sides, desired)
print(f"\nProbability = {prob:.4f} ({prob*100:.2f}%) out of {total} total outcomes")
