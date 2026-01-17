# I/A, B: Add meg a heti tanulással töltött órák számát
# I/C: Megfelelő felkészülés
# A: felhasználói bekérés -> hány órát tanul egy héten
# B 0-4 ->Nem elegendő felkészülés, 5-9 -> Megfelelő felkészülés, legalább 10 ->Kiemelkedő szorgalom
# C Negatív: Hibás adat
# D feleljen meg a mintának

min_hours = 0

def input_1() -> int:
    valid_input = False
    hours = 0
    print("I/A,D:")
    print()
    while not valid_input:
        try:
            hours = int(input("Hány órát tanulsz egy héten?"))
            if hours > min_hours:
                valid_input = True
        except ValueError:
            print("I/C:")
            print("Kérem 0 vagy annál magasabb SZÁMOT adjon meg!")
    return hours

def print_input():
    hours = input()
    print("I/B:")
    print()
    if hours > 10:
        print("Kiemelkedő szorgalom!")
    elif 4 < hours < 10:
        print("Megfelelő felkészülés.")
    else:
        print("Nem elegendő a felkészülés.")
        
def eldontes():
    input_1()
    print_input()

