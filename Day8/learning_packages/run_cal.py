from maths_ops import calculate

def main():
    print("Testing addition: 10 + 5 =", calculate(10, 5, "add"))
    print("Testing subtraction: 10 - 5 =", calculate(10, 5, "subtract"))
    print("Testing multiplication: 10 * 5 =", calculate(10, 5, "multiply"))
    print("Testing division: 10 / 5 =", calculate(10, 5, "divide"))

if __name__ == "__main__":
    main()