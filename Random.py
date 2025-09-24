from random import randint

print("Welcome to the Dice Roller")
print("Available dice, d4, d6, d8, d10. d12. d20")

die_sides = int(input("Which die would you like to roll? (Enter 4, 6, 8, 10. 12, or 20: "))

# TODO: add ors with 8, 10, 12, 20
if die_sides == 4 or die_sides == 6 or die_sides == 8 or die_sides == 10 or die_sides ==12 or die_sides == 20:
    die_result = randint(1, die_sides)
    print(f"You rolled a d{die_sides}: {die_result}")
else:
    print("Sorry, that's not a valid die type. Please run the program agina.")

print()
print("All done!")