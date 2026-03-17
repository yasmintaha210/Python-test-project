def get_numbers(n, even=True):
    for number in range(n):
        if number % 2 == 0:
            # number is even
            if even:
                print(number)
        else:
            # number is odd
            if not even:
                print(number)


get_numbers(20)
get_numbers(20, False)

<<<<<<< HEAD
# New code
test = 10
