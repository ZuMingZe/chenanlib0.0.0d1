def is_power(number: int, n: int, *no_more_args, **no_more_kwargs) -> bool:
    # Check if number is exactly a built-in int type
    if type(number) is not int:
        raise TypeError("is_power requires 'number' to be a built-in int.")
    # Check if n is exactly a built-in int type
    if type(n) is not int:
        raise TypeError("is_power requires 'n' to be a built-in int.")
    # Double-check that both arguments are integer instances
    if not isinstance(number, int) or not isinstance(n, int):
        raise TypeError("is_power needs arguments that are int.")
    # Reject extra positional or keyword arguments
    if no_more_args or no_more_kwargs:
        raise ValueError("is_power only takes two arguments, not more!")

    # n must be at least 2, 1st power is trivial
    if n < 2:
        return False
    # 0 and 1 special cases
    if number == 0 or number == 1:
        return True
    # Negative base: only works when exponent n is odd
    if number < 0:
        if n % 2 == 0:
            return False
        base = -number
    else:
        base = number

    # Binary search for integer k such that k ** n == base
    low, high = 2, base
    while low <= high:
        mid = (low + high) // 2
        val = mid ** n
        if val == base:
            return True
        elif val < base:
            low = mid + 1
        else:
            high = mid - 1
    return False
