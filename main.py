def get_squares_and_separate_odd_even():
    """
    Prompts the user for a range, calculates the squares of numbers
    within that range, and then separates the odd and even square values.
    """
    while True:
        try:
            start_range = int(input("Enter the starting number of the range: "))
            end_range = int(input("Enter the ending number of the range: "))
            if start_range > end_range:
                print("Starting number cannot be greater than the ending number. Please try again.")
            else:
                break
        except ValueError:
            print("Invalid input. Please enter integers for the range.")

    squares = []
    odd_squares = []
    even_squares = []

    for num in range(start_range, end_range + 1):
        square = num ** 2
        squares.append(square)
        if square % 2 == 0:
            even_squares.append(square)
        else:
            odd_squares.append(square)

    print(f"\nSquares of numbers in the range [{start_range}, {end_range}]:")
    print(squares)
    print("\nOdd squares:")
    print(odd_squares)
    print("\nEven squares:")
    print(even_squares)

# Call the function to execute the program
get_squares_and_separate_odd_even()