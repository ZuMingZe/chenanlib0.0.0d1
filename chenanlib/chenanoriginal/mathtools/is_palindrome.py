def is_palindrome(number: int, *no_more_args, **no_more_kwargs) -> bool:
    # Check if the input is exactly a built-in int type
    if type(number) is not int:
        raise TypeError("is_palindrome requires a built-in int.")
    # Double-check that the argument is an integer instance
    elif not isinstance(number, int):
        raise TypeError("is_palindrome needs an argument that is an int.")
    # Reject extra positional or keyword arguments
    elif no_more_args or no_more_kwargs:
        raise ValueError("is_palindrome only takes one argument, not two or more!")

    # Negative numbers are not palindromes
    if number < 0:
        return False

    original = number
    reversed_num = 0
    # Reverse the digits
    while number > 0:
        digit = number % 10
        reversed_num = reversed_num * 10 + digit
        number = number // 10

    return reversed_num == original
