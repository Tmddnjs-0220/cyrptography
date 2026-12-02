from cryptography2 import FastMLSR
from statistics import pstdev


def frequency(bits, size):
    count = [0] * (2 ** size)

    for i in range(0, len(bits) - size + 1, size):
        value = 0

        for j in range(size):
            value = value * 2 + bits[i + j]

        count[value] += 1

    return count


def analyze(name, bits):
    print(name)

    print("Starting bits:", *bits[:12])
    print("Ending bits:", *bits[-12:])

    # Remove the last 15 bits
    bits = bits[:-15]

    result = []

    for size in [1, 2, 8]:
        count = frequency(bits, size)
        std = pstdev(count)

        print("Group size:", size)

        for i in range(len(count)):
            print(i, ":", count[i])

        print("Standard deviation:", round(std, 4))
        print()

        result.append(std)

    return result


if __name__ == "__main__":

    n = 10000000

    # Case 1
    key1 = [0] * 128
    case1 = FastMLSR(128, [128, 7, 2, 1], key1)

    # Case 2
    key2 = [0] * 5
    case2 = FastMLSR(5, [5, 4, 3, 2], key2)

    result1 = case1.generate_binary(n)
    result2 = case2.generate_binary(n)

    analyze("Case 1", result1)
    analyze("Case 2", result2)
