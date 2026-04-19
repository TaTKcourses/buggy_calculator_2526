from calculator import add, subtract, multiply, divide
import utils


def main():
    print("Calculator Test")
    print(f"{add(5, 3)=}")
    print(f"{subtract(10, 4)=}")
    print(f"{subtract(4, 10)=}")
    print(f"{multiply(5, 3)=}")
    print(f"{multiply(1.5, 1.5)=}")
    print(f"{divide(8, 4)=}")
    print(f"{divide(6, 7)=}")
    print(f"{divide(0, 10)=}")
    print(f"{divide(10, 0)=}")
    print(f"{divide(0, 0)=}")
    print(f"{utils.is_even(7)=}")
    print(f"{utils.is_even(0)=}")
    print(f"{utils.factorial(5)=}")
    print(f"{utils.factorial(10)=}")


if __name__ == "__main__":
    main()
