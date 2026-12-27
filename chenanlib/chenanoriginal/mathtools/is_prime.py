def is_prime(number: int, *no_more_args, **no_more_kwargs) -> bool:
    # Check if the input is exactly a built-in int type
    if type(number) is not int:
        raise TypeError("is_prime requires a built-in int.")
    # Double-check that the argument is an integer instance
    elif not isinstance(number, int):
        raise TypeError("is_prime needs an argument that is an int.")
    # Reject extra positional or keyword arguments
    elif no_more_args or no_more_kwargs:
        raise ValueError("is_prime only takes one argument, not two or more!")

    # Numbers less than 2 are not prime
    if number < 2:
        return False
    # 2 is the only even prime number
    if number == 2:
        return True
    # Even numbers greater than 2 are not prime
    if number % 2 == 0:
        return False
    # Test only odd divisors up to the square root of the number
    i = 3
    while i * i <= number:
        if number % i == 0:
            return False
        i += 2
    return True
