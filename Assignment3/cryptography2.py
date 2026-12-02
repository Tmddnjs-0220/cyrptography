from crypotgraphy1 import MLSR
from time import perf_counter


class FastMLSR(MLSR):

    def generate_slice(self, n):
        result = []

        for i in range(n):
            output = self.state[-1]
            feedback = 0

            for j in self.index:
                feedback = feedback ^ self.state[j - 1]

            self.state[1:] = self.state[:-1]
            self.state[0] = feedback

            result.append(output)

        return result

    def generate_binary(self, n):
        result = []
        state = 0
        mask = 0

        for bit in self.state:
            state = (state << 1) | bit

        for i in self.index:
            mask = mask | (1 << (self.power - i))

        for i in range(n):
            output = state & 1

            feedback = (state & mask).bit_count() % 2

            state = (state >> 1) | (feedback << (self.power - 1))

            result.append(output)

        self.state = []

        for i in range(self.power - 1, -1, -1):
            self.state.append((state >> i) & 1)

        return result


def measure_time(power, index, key, n):

    case1 = FastMLSR(power, index, key)
    case2 = FastMLSR(power, index, key)
    case3 = FastMLSR(power, index, key)

    # Normal shift
    start = perf_counter()
    result1 = case1.generate(n)
    end = perf_counter()
    time1 = end - start

    # List slicing
    start = perf_counter()
    result2 = case2.generate_slice(n)
    end = perf_counter()
    time2 = end - start

    # Binary shift
    start = perf_counter()
    result3 = case3.generate_binary(n)
    end = perf_counter()
    time3 = end - start

    save1 = (time1 - time2) / time1 * 100
    save2 = (time1 - time3) / time1 * 100

    print("Power:", power)
    print("Normal shift:", round(time1, 4), "seconds")
    print("List slicing:", round(time2, 4), "seconds")
    print("Binary shift:", round(time3, 4), "seconds")

    print("List slicing time saved:", round(save1, 2), "%")
    print("Binary shift time saved:", round(save2, 2), "%")

    print("Same output:", result1 == result2 == result3)
    print()


if __name__ == "__main__":

    n = 10000000

    # Case 1
    measure_time(128, [128, 7, 2, 1], [0] * 128, n)

    # Case 2
    measure_time(5, [5, 4, 3, 2], [0] * 5, n)
