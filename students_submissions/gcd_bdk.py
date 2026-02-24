def gcd(a: int, b: int) -> int:
    """
    Calculate the greatest common divisor (GCD) of two integers a and b
    using the Euclidean algorithm.

    NO LOOPS allowed (use recursion).
    If input is invalid, print an informative message and return None.
    """
    if not isinstance(a, int) or not isinstance(b, int):
        print("Error: gcd expects two integers.")
        return None

    a = abs(a)
    b = abs(b)

    if a == 0 and b == 0:
        print("Error: gcd(0, 0) is undefined.")
        return None

    if b == 0:
        return a

    return gcd(b, a % b)


# Basic tests (optional)
print(gcd(54, 24))   # expected 6
print(gcd(0, 5))     # expected 5
print(gcd(-54, 24))  # expected 6
print(gcd(17, 13))   # expected 1
print(gcd(0, 0))     # expected error + None
