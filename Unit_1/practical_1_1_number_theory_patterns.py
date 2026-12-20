# Name: Aditya Pratap Singh
# Roll Number: RU-25-10105
# Unit: Unit 1
# Question Number: 1.1

"""Menu-Driven Number Theory & Pattern Suite."""


def read_int(prompt: str, min_value: int | None = None, max_value: int | None = None) -> int:
    """Read an integer from user input with explicit casting and bounds validation."""
    while True:
        raw_value = input(prompt).strip()
        try:
            number = int(raw_value)
        except ValueError:
            print("Invalid input: please enter a valid integer.")
            continue

        if min_value is not None and number < min_value:
            print(f"Value must be at least {min_value}.")
            continue
        if max_value is not None and number > max_value:
            print(f"Value must be at most {max_value}.")
            continue
        return number


def is_prime(number: int) -> bool:
    """Return True if number is prime, False otherwise."""
    if number < 2:
        return False
    if number == 2:
        return True
    if number % 2 == 0:
        return False
    limit = int(number ** 0.5) + 1
    for divisor in range(3, limit, 2):
        if number % divisor == 0:
            return False
    return True


def prime_factors(number: int) -> list[int]:
    """Return the prime factorization of an integer >= 2."""
    if number < 2:
        return []
    factors: list[int] = []
    remaining = number
    while remaining % 2 == 0:
        factors.append(2)
        remaining //= 2
    divisor = 3
    while divisor * divisor <= remaining:
        while remaining % divisor == 0:
            factors.append(divisor)
            remaining //= divisor
        divisor += 2
    if remaining > 1:
        factors.append(remaining)
    return factors


def is_armstrong(number: int) -> bool:
    """Check whether a non-negative integer is an Armstrong (narcissistic) number."""
    if number < 0:
        return False
    digits = str(number)
    power = len(digits)
    total = 0
    for ch in digits:
        total += int(ch) ** power
    return total == number


def is_palindrome_number(number: int) -> bool:
    """Check whether an integer reads the same forward and backward."""
    if number < 0:
        return False
    original = number
    reversed_num = 0
    temp = number
    while temp > 0:
        reversed_num = reversed_num * 10 + (temp % 10)
        temp //= 10
    return original == reversed_num


def compute_gcd(a: int, b: int) -> int:
    """Compute Greatest Common Divisor using the Euclidean modulo operator."""
    x, y = abs(a), abs(b)
    while y != 0:
        x, y = y, x % y
    return x


def compute_lcm(a: int, b: int) -> int:
    """Compute Least Common Multiple using arithmetic operators."""
    if a == 0 or b == 0:
        return 0
    gcd_val = compute_gcd(a, b)
    return abs(a * b) // gcd_val


def print_numeric_pyramid(rows: int) -> None:
    """Print a centered palindromic numeric pyramid using nested for loops."""
    for row in range(1, rows + 1):
        for _ in range(rows - row):
            print("  ", end="")
        for inc in range(1, row + 1):
            print(f"{inc} ", end="")
        for dec in range(row - 1, 0, -1):
            print(f"{dec} ", end="")
        print()


def display_menu() -> None:
    """Print the interactive menu options."""
    print("\n=== Menu-Driven Number Theory & Pattern Suite ===")
    print("1. Prime Check & Prime Factors")
    print("2. Armstrong & Palindrome Verification")
    print("3. GCD & LCM Calculation")
    print("4. Nested-Loop Numeric Pyramid Pattern")
    print("5. Future Module (Placeholder)")
    print("6. Exit")


def main() -> None:
    """Run the main menu loop demonstrating continue, pass, and break."""
    while True:
        display_menu()
        try:
            choice_raw = input("Enter your choice (1-6): ").strip()
            choice = int(choice_raw)
        except ValueError:
            print("Invalid choice: enter an integer from 1 to 6.")
            continue
        except EOFError:
            break

        if choice < 1 or choice > 6:
            print("Choice out of range (1-6). Try again.")
            continue

        if choice == 1:
            n = read_int("Enter an integer to analyze: ")
            prime_status = "is a PRIME number" if is_prime(n) else "is NOT a prime number"
            factors = prime_factors(n)
            print(f"Result: {n} {prime_status}.")
            print(f"Prime Factors: {factors if factors else 'None (only defined for integers >= 2)'}")
        elif choice == 2:
            n = read_int("Enter an integer to verify: ")
            arm_msg = "IS" if is_armstrong(n) else "is NOT"
            pal_msg = "IS" if is_palindrome_number(n) else "is NOT"
            print(f"{n} {arm_msg} an Armstrong number.")
            print(f"{n} {pal_msg} a Palindrome number.")
        elif choice == 3:
            a = read_int("Enter first integer: ")
            b = read_int("Enter second integer: ")
            gcd_val = compute_gcd(a, b)
            lcm_val = compute_lcm(a, b)
            print(f"GCD({a}, {b}) = {gcd_val}")
            print(f"LCM({a}, {b}) = {lcm_val}")
        elif choice == 4:
            rows = read_int("Enter number of pyramid rows (1-15): ", min_value=1, max_value=15)
            print("\nNumeric Pyramid Pattern:")
            print_numeric_pyramid(rows)
        elif choice == 5:
            # Reserved for future enhancement using pass
            pass
            print("Option 5 is reserved as a future placeholder.")
        elif choice == 6:
            print("Exiting Number Theory & Pattern Suite. Goodbye!")
            break


if __name__ == "__main__":
    main()
