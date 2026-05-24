import math

def fft(signal):
    N = len(signal)

    result = signal[:]

    def is_power_of_two(n):
        return n & (n - 1) == 0

    if not is_power_of_two(len(signal)):
        raise Exception("The length of signal must be power of two")
    
    def bit_reversal_sort(origin):
        rev = 0

        for num in range(1, N):
            bit = N >> 1

            while rev >= bit:
                rev -= bit; bit >>= 1
            rev += bit

            if num < rev:
                origin[num], origin[rev] = \
                origin[rev], origin[num]  

    bit_reversal_sort(result)

    def multiply(origin):
        step = 2

        while step <= N:
            halfstep = step // 2
            twindle = complex(
                math.cos(-2 * math.pi / step),
                math.sin(-2 * math.pi / step)
            )

            for i in range(0, N, step):
                w = complex(1, 0)

                for k in range(halfstep):
                    even = origin[i + k]
                    odd  = origin[i + k + halfstep] * w

                    origin[i + k]            = even + odd
                    origin[i + k + halfstep] = even - odd

                    w *= twindle

            step *= 2

    multiply(result)

    return result
