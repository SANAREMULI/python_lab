from utils import square, is_even, celsius_to_fahrenheit, greet


def main():
    value = int(input("Enter a number: "))
    print(f"Square: {square(value)}")
    print(f"Even or odd: {'Even' if is_even(value) else 'Odd'}")
    print(f"Fahrenheit: {celsius_to_fahrenheit(value):.2f}")
    print(greet("Student"))


if __name__ == "__main__":
    main()
