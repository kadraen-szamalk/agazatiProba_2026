# eredmenyek függvény
# II/A,B :7db random szám (-2 és 5 között) listába visszaadva
# pontosvesszővel kiírni a lista elemeit
# II/C paraméter lista, "eredménytelen" függvény,
    # hány negatív szám? minden negatív szám egy "próbálkozás"
    # "Sikertelen próbálkozások száma: X"
import random
RANDOM_MIN = -2
RANDOM_MAX = 5
NUMBER_COUNT = 7

numbers = []

def generate_numbers():
    global numbers
    numbers = [random.randint(RANDOM_MIN, RANDOM_MAX) for _ in range(NUMBER_COUNT)]

def print_numbers():
    print("II/A, B: ")
    print()
    print("; ".join(map(str, numbers)))
    print()

def negative_numbers():
    count = 0
    for num in numbers:
        if num < 0:
            count += 1
    return count

def print_negative():
    count = negative_numbers()
    print(f"A sikertelen próbálkozások száma: {count}")

def sorozat():
    generate_numbers()
    print_numbers()
    negative_numbers()
    print_negative()