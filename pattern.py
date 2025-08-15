def number_pyramid(n):
    for i in range(1, n + 1):
        # Print leading spaces
        for space in range(n - i):
            print(" ", end="")

        # Print numbers from 1 to i
        for num in range(1, i + 1):
            print(num, end=" ")

        print()  # Move to the next line

# Example usage
rows = 5
number_pyramid(rows)
