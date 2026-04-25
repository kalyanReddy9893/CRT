def Collatz_Sequence(n: int) -> list:
    sequence = [n]

    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        sequence.append(n)

    return sequence


if _name_ == "_main_":
    n = int(input())
    print(Collatz_Sequence(n))