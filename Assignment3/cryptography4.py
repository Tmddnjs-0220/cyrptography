from cryptography2 import FastMLSR
from cryptography3 import analyze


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

    # Case 1 XOR Case 2
    combined = []

    for i in range(n):
        combined.append(result1[i] ^ result2[i])

    # Standard deviation
    std1 = analyze("Case 1", result1)
    std2 = analyze("Case 2", result2)
    std3 = analyze("Case 1 XOR Case 2", combined)

    size = [1, 2, 8]

    print("Standard deviation comparison")

    for i in range(3):
        print("Group size:", size[i])
        print("Case 1:", round(std1[i], 4))
        print("Case 2:", round(std2[i], 4))
        print("Case 1 XOR Case 2:", round(std3[i], 4))
        print()
