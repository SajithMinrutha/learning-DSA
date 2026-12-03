def factorial(number):
    if number < 1:
        return 1
    return number * factorial(number - 1)


def walk(steps):
    if steps < 1:
        return
    walk(steps - 1)
    print("walking")


def power(base, exponent):
    if exponent < 1:
        return 1
    return base * power(base, exponent - 1)


def main():
    walk(5)
    print(factorial(10))
    print(power(2, 8))


if __name__ == "__main__":
    main()
