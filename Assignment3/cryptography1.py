class MLSR:
    def __init__(self, power, index, key):
        self.power = power
        self.index = index
        self.load_key(key)

        # power = Highest power of the polynomial
        # index = Positions used for XOR
        # key = Initial state

    def load_key(self, key):
        if len(key) != self.power:
            raise ValueError("Invalid key length")

        for bit in key:
            if bit != 0 and bit != 1:
                raise ValueError("Key must contain only 0 and 1")

        if key == [0] * self.power:
            key = [1, 0, 0, 0, 0] * self.power
            key = key[:self.power]

        self.state = key.copy()

    def shift(self):
        output = self.state[-1]
        feedback = 0

        for i in self.index:
            feedback = feedback ^ self.state[i - 1]

        for i in range(self.power - 1, 0, -1):
            self.state[i] = self.state[i - 1]

        self.state[0] = feedback

        return output

    def generate(self, n):
        result = []

        for i in range(n):
            result.append(self.shift())

        return result


if __name__ == "__main__":

    # Case 1
    key1 = [0] * 128
    case1 = MLSR(128, [128, 7, 2, 1], key1)

    # Case 2
    key2 = [0] * 5
    case2 = MLSR(5, [5, 4, 3, 2], key2)

    result1 = case1.generate(20)
    result2 = case2.generate(20)

    print("Case 1:", *result1)
    print("Case 2:", *result2)
