# Name: Aditya Pratap Singh
# Roll Number: RU-25-10105
# Unit: Unit 2
# Question Number: 2.2

"""Functional Data Pipeline & Recursive Toolkit."""

TOTAL_OPERATIONS = 0


def record_operation(operation_name: str) -> str:
    """Increment the global operation counter and demonstrate local vs global scope."""
    global TOTAL_OPERATIONS
    TOTAL_OPERATIONS += 1
    local_label = f"Operation #{TOTAL_OPERATIONS}: {operation_name}"
    return local_label


def recursive_fibonacci(n: int) -> int:
    """Return the n-th Fibonacci number (0-indexed) recursively."""
    if n < 0:
        raise ValueError("Fibonacci index must be non-negative.")
    if n <= 1:
        return n
    return recursive_fibonacci(n - 1) + recursive_fibonacci(n - 2)


def generate_fibonacci_sequence(terms: int) -> list[int]:
    """Generate a list of Fibonacci numbers up to the requested number of terms."""
    return [recursive_fibonacci(i) for i in range(terms)]


def recursive_factorial(n: int) -> int:
    """Compute factorial of a non-negative integer recursively."""
    if n < 0:
        raise ValueError("Factorial is undefined for negative integers.")
    if n in (0, 1):
        return 1
    return n * recursive_factorial(n - 1)


def recursive_list_sum(numbers: list[float]) -> float:
    """Compute the sum of a list recursively."""
    if not numbers:
        return 0.0
    return numbers[0] + recursive_list_sum(numbers[1:])


def recursive_binary_search(sorted_nums: list[int], target: int, low: int, high: int) -> int:
    """Perform binary search recursively and return target index or -1."""
    if low > high:
        return -1
    mid = (low + high) // 2
    if sorted_nums[mid] == target:
        return mid
    if sorted_nums[mid] > target:
        return recursive_binary_search(sorted_nums, target, low, mid - 1)
    return recursive_binary_search(sorted_nums, target, mid + 1, high)


def format_metric_report(
    metric_name: str,
    value: float,
    unit: str = "units",
    precision: int = 2,
) -> str:
    """Demonstrate default and keyword arguments when formatting computed metrics."""
    local_prefix = "[REPORT]"
    return f"{local_prefix} {metric_name}: {value:.{precision}f} {unit}"


def demonstrate_scope() -> None:
    """Show local variable shadowing vs global TOTAL_OPERATIONS tracking."""
    local_operations_note = "This string lives strictly in local scope."
    status = record_operation("Scope Inspection")
    print(f"\n{status}")
    print(f"Local variable value  : {local_operations_note}")
    print(f"Global TOTAL_OPERATIONS: {TOTAL_OPERATIONS}")
    print(format_metric_report("Tracked Calls", float(TOTAL_OPERATIONS), unit="calls", precision=0))
    print(format_metric_report(value=95.5, metric_name="Pipeline Score"))


def run_functional_pipeline(raw_numbers: list[int], discount_pct: float = 10.0) -> None:
    """Clean negatives, extract evens, and apply discount/square transformations using lambda/filter/map."""
    non_negative = list(filter(lambda x: x >= 0, raw_numbers))
    evens = list(filter(lambda x: x % 2 == 0, non_negative))
    factor = 1.0 - (discount_pct / 100.0)
    discounted = list(map(lambda x: round(x * factor, 2), evens))
    squared = list(map(lambda x: x ** 2, evens))

    log = record_operation("Functional Data Pipeline")
    print(f"\n{log}")
    print(f"Original Input       : {raw_numbers}")
    print(f"Non-Negative (filter): {non_negative}")
    print(f"Even Numbers (filter): {evens}")
    print(f"Discounted -{discount_pct:.0f}% (map): {discounted}")
    print(f"Squared Values (map) : {squared}")


def parse_int_list(raw_text: str) -> list[int]:
    """Parse space- or comma-separated integers from user input."""
    cleaned = raw_text.replace(",", " ").split()
    return [int(token) for token in cleaned]


def main() -> None:
    """Run the menu-driven functional pipeline and recursion toolkit."""
    while True:
        print("\n=== Functional Data Pipeline & Recursive Toolkit ===")
        print("1. Recursive Fibonacci & Factorial")
        print("2. Recursive List Sum & Binary Search")
        print("3. Arguments & Local vs Global Scope Demo")
        print("4. Functional Pipeline (lambda, filter, map)")
        print("5. Exit")

        try:
            choice = input("Enter choice (1-5): ").strip()
        except EOFError:
            break

        if choice == "1":
            try:
                terms = int(input("Enter number of Fibonacci terms (0-20): ").strip())
                fact_n = int(input("Enter integer for factorial (>= 0): ").strip())
                if terms < 0 or terms > 20:
                    print("Please keep Fibonacci terms between 0 and 20.")
                    continue
                fib_seq = generate_fibonacci_sequence(terms)
                fact_val = recursive_factorial(fact_n)
                print(record_operation("Fibonacci & Factorial"))
                print(f"Fibonacci ({terms} terms): {fib_seq}")
                print(f"Factorial ({fact_n}!)     : {fact_val}")
            except ValueError as exc:
                print(f"Invalid input: {exc}")
        elif choice == "2":
            try:
                nums = parse_int_list(input("Enter integers separated by spaces: "))
                target = int(input("Enter target integer to search: ").strip())
                total = recursive_list_sum([float(x) for x in nums])
                sorted_nums = sorted(nums)
                idx = recursive_binary_search(sorted_nums, target, 0, len(sorted_nums) - 1)
                print(record_operation("Recursive Sum & Binary Search"))
                print(f"Recursive Sum: {total:.0f}")
                print(f"Sorted List  : {sorted_nums}")
                print(f"Search Result: {'Found at index ' + str(idx) if idx != -1 else 'Not found'}")
            except ValueError:
                print("Invalid integer input.")
        elif choice == "3":
            demonstrate_scope()
        elif choice == "4":
            try:
                nums = parse_int_list(input("Enter integers (include negatives/odds/evens): "))
                discount = float(input("Enter discount % (default 10): ").strip() or "10")
                run_functional_pipeline(nums, discount_pct=discount)
            except ValueError:
                print("Invalid numeric input for pipeline.")
        elif choice == "5":
            print(f"Total operations executed in session: {TOTAL_OPERATIONS}")
            print("Exiting Toolkit. Goodbye!")
            break
        else:
            print("Invalid choice. Select 1-5.")


if __name__ == "__main__":
    main()
