"""recursive_toolkit.py - Fault-Tolerant Scientific Calculator & Logger.

Topics: recursion, default/keyword arguments, local vs global scope,
filter()/map() pipelines, standard library (math, logging), exceptions.
Every successful operation is counted and written to toolkit.log.
"""

import logging
import math

logging.basicConfig(filename="toolkit.log", level=logging.INFO,
                    format="%(asctime)s | %(levelname)s | %(message)s")

# ---------- Global state (scope demo + operation tracking) ----------
total_operations = 0
demo_counter = 0


def record_operation(name, detail=""):
    """Increment the GLOBAL operation counter and log the operation."""
    global total_operations
    total_operations += 1
    logging.info("Op #%d: %s %s", total_operations, name, detail)


# ---------- Validated input helpers ----------
def read_int(prompt, minimum=None, maximum=None):
    while True:
        try:
            value = int(input(prompt).strip())
        except ValueError:
            print("  Invalid input: enter a whole number.")
            continue
        if minimum is not None and value < minimum:
            print(f"  Value must be at least {minimum}.")
            continue
        if maximum is not None and value > maximum:
            print(f"  Value must be at most {maximum}.")
            continue
        return value


def read_float(prompt, minimum=None, maximum=None):
    while True:
        try:
            value = float(input(prompt).strip())
        except ValueError:
            print("  Invalid input: enter a number.")
            continue
        if not math.isfinite(value):
            print("  Please enter a finite number.")
            continue
        if minimum is not None and value < minimum:
            print(f"  Value must be at least {minimum}.")
            continue
        if maximum is not None and value > maximum:
            print(f"  Value must be at most {maximum}.")
            continue
        return value


def read_number_list(prompt):
    """Read numbers separated by spaces/commas; re-prompt until valid."""
    while True:
        tokens = input(prompt).replace(",", " ").split()
        if not tokens:
            print("  Enter at least one number.")
            continue
        try:
            numbers = [float(t) for t in tokens]
        except ValueError:
            print("  Invalid list: use numbers only, e.g. 5 -3 12 8.")
            continue
        if not all(math.isfinite(n) for n in numbers):
            print("  Please use finite numbers only.")
            continue
        return [int(n) if n == int(n) else n for n in numbers]


# =====================================================
# (a) Recursive functions
# =====================================================
def factorial(n):
    if n < 0:
        raise ValueError("factorial is not defined for negative numbers")
    if n <= 1:                                   # base case
        return 1
    return n * factorial(n - 1)                  # recursive case


def fibonacci(n, memo=None):
    """nth Fibonacci number (memoised so it stays fast)."""
    if n < 0:
        raise ValueError("Fibonacci index cannot be negative")
    if memo is None:
        memo = {}
    if n < 2:
        return n
    if n not in memo:
        memo[n] = fibonacci(n - 1, memo) + fibonacci(n - 2, memo)
    return memo[n]


def recursive_sum(values):
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])


def binary_search(items, target, low=0, high=None):
    """Recursive binary search on a SORTED list; returns index or -1."""
    if high is None:
        high = len(items) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if items[mid] == target:
        return mid
    if items[mid] < target:
        return binary_search(items, target, mid + 1, high)
    return binary_search(items, target, low, mid - 1)


def run_fibonacci():
    n = read_int("How many Fibonacci terms (1-500)? ", 1, 500)
    memo = {}
    seq = [fibonacci(i, memo) for i in range(n)]
    if n <= 30:
        print("Sequence:", seq)
    else:
        print("First 10 terms:", seq[:10])
        print(f"Term #{n}: {seq[-1]}")
    record_operation("fibonacci", f"n={n}")


def run_factorial():
    n = read_int("Enter n (0-900): ", 0, 900)
    result = factorial(n)
    text = str(result)
    if n <= 25:
        print(f"{n}! = {result}")
    else:
        print(f"{n}! has {len(text)} digits, starting {text[:15]}...")
    record_operation("factorial", f"n={n}")


def run_list_sum():
    values = read_number_list("Enter numbers (space/comma separated): ")
    total = recursive_sum(values)
    print(f"Recursive sum of {values} = {round(total, 6)}")
    record_operation("recursive_sum", f"{len(values)} items")


def run_binary_search():
    values = sorted(read_number_list("Enter numbers (space/comma separated): "))
    target = read_float("Number to search for: ")
    index = binary_search(values, target)
    print("Sorted list:", values)
    if index == -1:
        print(f"{target:g} was NOT found.")
    else:
        print(f"{target:g} found at index {index} of the sorted list.")
    record_operation("binary_search", f"target={target:g}")


# =====================================================
# (b) Default args, keyword args, local vs global scope
# =====================================================
def final_price(price, discount=10, gst=18, *, currency="Rs."):
    """discount and gst have DEFAULT values; currency is keyword-only."""
    after_discount = price * (1 - discount / 100)
    total = after_discount * (1 + gst / 100)
    return f"{currency} {total:,.2f}"


def run_argument_demo():
    price = read_float("Enter item price: ", 0)
    print(f"1. final_price(price)                 -> {final_price(price)}"
          "   (defaults: 10% off, 18% GST)")
    print(f"2. final_price(price, 20)             -> {final_price(price, 20)}"
          "   (positional override)")
    print(f"3. final_price(price, gst=5)          -> {final_price(price, gst=5)}"
          "   (keyword skips discount)")
    print("4. final_price(gst=0, price=price, discount=25, currency='INR')")
    print(f"                                      -> "
          f"{final_price(gst=0, price=price, discount=25, currency='INR')}"
          "   (any order)")
    record_operation("argument_demo", f"price={price:g}")


def local_increment():
    demo_counter = 0               # NEW local variable; shadows the global
    demo_counter += 1
    return demo_counter


def global_increment():
    global demo_counter            # refers to the module-level variable
    demo_counter += 1
    return demo_counter


def run_scope_demo():
    print(f"Global demo_counter at start      : {demo_counter}")
    print(f"local_increment() returned        : {local_increment()}")
    print(f"Global demo_counter after local   : {demo_counter}  (unchanged)")
    print(f"global_increment() returned       : {global_increment()}")
    print(f"Global demo_counter after global  : {demo_counter}  (modified)")
    record_operation("scope_demo")
    print(f"Total operations executed so far  : {total_operations}")


# =====================================================
# Scientific calculator (fault tolerant)
# =====================================================
def run_calculator():
    binary_ops = ("+", "-", "*", "/", "**")
    unary_ops = ("sqrt", "log", "sin", "cos")
    op = input("Operation (+ - * / ** sqrt log sin cos): ").strip().lower()
    if op not in binary_ops + unary_ops:
        print("  Unknown operation.")
        return
    try:
        if op in unary_ops:
            x = read_float("Enter value (sin/cos use radians): ")
            if op == "sqrt":
                result = math.sqrt(x)
            elif op == "log":
                result = math.log10(x)
            elif op == "sin":
                result = math.sin(x)
            else:
                result = math.cos(x)
            expression = f"{op}({x:g})"
        else:
            a = read_float("First number: ")
            b = read_float("Second number: ")
            if op == "+":
                result = a + b
            elif op == "-":
                result = a - b
            elif op == "*":
                result = a * b
            elif op == "/":
                result = a / b
            else:
                result = a ** b
            expression = f"{a:g} {op} {b:g}"
    except ZeroDivisionError:
        print("  Error: division by zero is undefined.")
        logging.error("ZeroDivisionError in calculator op '%s'", op)
    except ValueError as err:
        print(f"  Math domain error: {op}() is not defined for that input.")
        logging.error("ValueError in calculator op '%s': %s", op, err)
    except OverflowError:
        print("  Error: result is too large to represent.")
        logging.error("OverflowError in calculator op '%s'", op)
    else:
        print(f"  {expression} = {result:.10g}")
        record_operation("calculator", expression)
    finally:
        logging.info("Calculator attempt finished")


# =====================================================
# (c) Data-transformation pipeline: filter() + map()
# =====================================================
def run_pipeline():
    data = read_number_list("Enter a list of numbers (e.g. 5 -3 12 8 7 -10 6): ")
    rate = read_float("Discount percentage (0-100): ", 0, 100)

    cleaned = list(filter(lambda x: x >= 0, data))
    evens = list(filter(lambda x: x == int(x) and int(x) % 2 == 0, cleaned))
    discounted = list(map(lambda x: round(x * (1 - rate / 100), 2), evens))
    squared = list(map(lambda x: x ** 2, evens))

    print(f"\nOriginal data        : {data}")
    print(f"1. filter  (>= 0)    : {cleaned}")
    print(f"2. filter  (evens)   : {evens}")
    if evens:
        print(f"3. map  ({rate:g}% off)  : {discounted}")
        print(f"4. map  (squared)    : {squared}")
    else:
        print("No even non-negative numbers left, so nothing to map.")
    record_operation("pipeline", f"{len(data)} items")


# =====================================================
# Menu driver
# =====================================================
def main():
    actions = {
        1: run_fibonacci,
        2: run_factorial,
        3: run_list_sum,
        4: run_binary_search,
        5: run_argument_demo,
        6: run_scope_demo,
        7: run_calculator,
        8: run_pipeline,
    }
    logging.info("Session started")
    while True:
        print("\n===== RECURSIVE TOOLKIT & CALCULATOR =====")
        print("1. Fibonacci sequence")
        print("2. Factorial")
        print("3. Recursive list sum")
        print("4. Recursive binary search")
        print("5. Default & keyword arguments demo")
        print("6. Local vs global scope demo")
        print("7. Scientific calculator")
        print("8. Data pipeline (filter + map)")
        print("0. Exit")

        choice = read_int("Choose an option: ")
        if choice == 0:
            print(f"\nTotal operations executed: {total_operations}")
            print("Log saved to toolkit.log. Goodbye!")
            logging.info("Session ended after %d operations", total_operations)
            break
        action = actions.get(choice)
        if action is None:
            print("  Invalid option: choose between 0 and 8.")
            continue
        try:
            action()
        except RecursionError:
            print("  Error: input too large for recursion. Try a smaller one.")
            logging.error("RecursionError in option %d", choice)
        except (KeyboardInterrupt, EOFError):
            print("\n  Input cancelled; returning to the menu.")
        except Exception as err:                       # last-resort safety net
            print(f"  Unexpected error: {err}")
            logging.exception("Unexpected error in option %d", choice)


if __name__ == "__main__":
    main()
