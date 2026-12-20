"""Multi-option console number toolkit.

Concepts used: while, for, if-elif-else, explicit type casting (int/str),
input validation, continue (re-prompt), pass (placeholder), break (exit).
"""


def read_int(prompt, minimum=1):
    """Keep asking until the user enters a valid whole number >= minimum."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)              # explicit type casting str -> int
        except ValueError:
            print("  Invalid input: please enter a whole number.")
            continue
        if value < minimum:
            print(f"  Number must be at least {minimum}.")
            continue
        return value


# ---------- (a) Prime check & prime factors ----------
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def prime_factors(n):
    factors = []
    divisor = 2
    while divisor * divisor <= n:
        while n % divisor == 0:
            factors.append(divisor)
            n //= divisor
        divisor += 1
    if n > 1:
        factors.append(n)
    return factors


def option_prime():
    n = read_int("Enter a number (>= 2): ", 2)
    if is_prime(n):
        print(f"{n} is a prime number.")
    else:
        print(f"{n} is NOT a prime number.")
    print(f"Prime factors of {n}: {' x '.join(str(f) for f in prime_factors(n))}")


# ---------- (b) Armstrong & Palindrome ----------
def is_armstrong(n):
    digits = str(n)                       # explicit casting int -> str
    power = len(digits)
    total = 0
    for d in digits:
        total += int(d) ** power          # explicit casting str -> int
    return total == n


def is_palindrome(n):
    original, reversed_num = n, 0
    while n > 0:
        reversed_num = reversed_num * 10 + n % 10
        n //= 10
    return original == reversed_num


def option_armstrong_palindrome():
    n = read_int("Enter a number (>= 0): ", 0)
    if is_armstrong(n):
        print(f"{n} is an Armstrong number.")
    else:
        print(f"{n} is NOT an Armstrong number.")
    if is_palindrome(n):
        print(f"{n} is a Palindrome.")
    else:
        print(f"{n} is NOT a Palindrome.")


# ---------- (c) GCD / LCM using operators ----------
def option_gcd_lcm():
    a = read_int("Enter first number: ")
    b = read_int("Enter second number: ")
    x, y = a, b
    while y != 0:                         # Euclidean algorithm using % operator
        x, y = y, x % y
    gcd = x
    lcm = (a * b) // gcd                  # LCM via multiplication and floor division
    print(f"GCD({a}, {b}) = {gcd}")
    print(f"LCM({a}, {b}) = {lcm}")


# ---------- (d) Numeric pyramid (nested loops) ----------
def option_pyramid():
    rows = read_int("Enter number of rows (1-9): ")
    if rows > 9:
        print("  Please use 9 or fewer rows so the pattern stays aligned.")
        return
    for i in range(1, rows + 1):
        line = "  " * (rows - i)           # leading spaces
        for j in range(1, i + 1):         # ascending 1..i
            line += str(j) + " "
        for j in range(i - 1, 0, -1):     # descending i-1..1
            line += str(j) + " "
        print(line)


# ---------- Main menu ----------
def main():
    while True:
        print("\n===== NUMBER TOOLKIT =====")
        print("1. Prime check & prime factors")
        print("2. Armstrong & Palindrome verification")
        print("3. GCD & LCM")
        print("4. Numeric pyramid pattern")
        print("5. Coming soon...")
        print("0. Exit")

        raw = input("Choose an option: ").strip()
        try:
            choice = int(raw)             # explicit casting of menu choice
        except ValueError:
            print("Invalid choice: please enter a number from the menu.")
            continue

        if choice == 1:
            option_prime()
        elif choice == 2:
            option_armstrong_palindrome()
        elif choice == 3:
            option_gcd_lcm()
        elif choice == 4:
            option_pyramid()
        elif choice == 5:
            pass                          # placeholder for a future option
        elif choice == 0:
            print("Goodbye!")
            break
        else:
            print("Invalid choice: pick a number between 0 and 5.")
            continue


if __name__ == "__main__":
    main()
