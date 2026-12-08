import argparse


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def main():
    operations = {"add": add, "subtract": subtract}
    parser = argparse.ArgumentParser(description="Add or subtract two integers.")
    parser.add_argument("operation", choices=operations)
    parser.add_argument("a", type=int, help="first integer")
    parser.add_argument("b", type=int, help="second integer")
    args = parser.parse_args()
    print(operations[args.operation](args.a, args.b))


if __name__ == "__main__":
    main()
