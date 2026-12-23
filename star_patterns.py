def square(n=5):
    for i in range(n):
        for j in range(n):
            if j == n - 1:
                print("*")
            else:
                print("* ", end="")


def right_triangle(n=5):
    for i in range(1, n + 1):
        for j in range(i):
            if j == i - 1:
                print("*")
            else:
                print("* ", end="")


def inverted_right_triangle(n=5):
    for i in range(n, 0, -1):
        for j in range(i):
            if j == i - 1:
                print("*")
            else:
                print("* ", end="")


def left_triangle(n=5):
    for i in range(1, n + 1):
        for j in range(n - i):
            print("  ", end="")
        for j in range(i):
            if j == i - 1:
                print("*")
            else:
                print("* ", end="")


def pyramid(n=5):
    for i in range(1, n + 1):
        for j in range(n - i):
            print("  ", end="")
        for j in range(2 * i - 1):
            if j == 2 * i - 2:
                print("*")
            else:
                print("* ", end="")


def inverted_pyramid(n=5):
    for i in range(n, 0, -1):
        for j in range(n - i):
            print("  ", end="")
        for j in range(2 * i - 1):
            if j == 2 * i - 2:
                print("*")
            else:
                print("* ", end="")


def diamond(n=5):
    for i in range(1, n + 1):
        for j in range(n - i):
            print(" ", end="")
        for j in range(2 * i - 1):
            print("*", end="")
        print()
    for i in range(n - 1, 0, -1):
        for j in range(n - i):
            print(" ", end="")
        for j in range(2 * i - 1):
            print("*", end="")
        print()


def hollow_square(n=5):
    for i in range(n):
        for j in range(n):
            if i == 0 or i == n - 1 or j == 0 or j == n - 1:
                symbol = "*"
            else:
                symbol = " "
            if j == n - 1:
                print(symbol)
            else:
                print(symbol + " ", end="")


def hollow_triangle(n=5):
    for i in range(1, n + 1):
        for j in range(i):
            if i == n or j == 0 or j == i - 1:
                symbol = "*"
            else:
                symbol = " "
            if j == i - 1:
                print(symbol)
            else:
                print(symbol + " ", end="")


def right_aligned_inverted_triangle(n=5):
    for i in range(n, 0, -1):
        for j in range(n - i):
            print("  ", end="")
        for j in range(i):
            if j == i - 1:
                print("*")
            else:
                print("* ", end="")


def increasing_decreasing_triangle(n=5):
    for i in range(1, n + 1):
        for j in range(i):
            if j == i - 1:
                print("*")
            else:
                print("* ", end="")
    for i in range(n - 1, 0, -1):
        for j in range(i):
            if j == i - 1:
                print("*")
            else:
                print("* ", end="")


def hollow_pyramid(n=5):
    for i in range(1, n):
        for j in range(n - i):
            print(" ", end="")
        for j in range(2 * i - 1):
            if j == 0 or j == 2 * i - 2:
                print("*", end="")
            else:
                print(" ", end="")
        print()
    for j in range(2 * n - 1):
        print("*", end="")
    print()


def x_pattern(n=5):
    for i in range(n):
        last = max(i, n - 1 - i)
        for j in range(last + 1):
            if j == i or j == n - 1 - i:
                print("*", end="")
            else:
                print(" ", end="")
            if j < last:
                print(" ", end="")
        print()


def plus_pattern(n=5):
    middle = n // 2
    for i in range(n):
        if i == middle:
            for j in range(n):
                if j == n - 1:
                    print("*")
                else:
                    print("* ", end="")
        else:
            for j in range(middle):
                print("  ", end="")
            print("*")


def z_pattern(n=5):
    for i in range(n):
        if i == 0 or i == n - 1:
            for j in range(n):
                if j == n - 1:
                    print("*")
                else:
                    print("* ", end="")
        else:
            for j in range(n - 1 - i):
                print("  ", end="")
            print("*")


def hollow_diamond(n=5):
    for i in range(1, n + 1):
        for j in range(n - i):
            print(" ", end="")
        for j in range(2 * i - 1):
            if j == 0 or j == 2 * i - 2:
                print("*", end="")
            else:
                print(" ", end="")
        print()
    for i in range(n - 1, 0, -1):
        for j in range(n - i):
            print(" ", end="")
        for j in range(2 * i - 1):
            if j == 0 or j == 2 * i - 2:
                print("*", end="")
            else:
                print(" ", end="")
        print()


def hourglass(n=5):
    for i in range(n, 0, -1):
        for j in range(n - i):
            print(" ", end="")
        for j in range(i):
            if j == i - 1:
                print("*")
            else:
                print("* ", end="")
    for i in range(2, n + 1):
        for j in range(n - i):
            print(" ", end="")
        for j in range(i):
            if j == i - 1:
                print("*")
            else:
                print("* ", end="")


def hollow_inverted_triangle(n=5):
    for i in range(n, 0, -1):
        for j in range(i):
            if i == n or j == 0 or j == i - 1:
                symbol = "*"
            else:
                symbol = " "
            if j == i - 1:
                print(symbol)
            else:
                print(symbol + " ", end="")


def butterfly(n=5):
    middle = (n + 1) // 2
    for row in range(1, n + 1):
        stars = row if row <= middle else n - row + 1
        for j in range(n):
            if j < stars or j >= n - stars:
                symbol = "*"
            else:
                symbol = " "
            if j == n - 1:
                print(symbol)
            else:
                print(symbol + " ", end="")


def stars_increasing(n=5):
    for i in range(1, n + 1):
        for j in range(i):
            print("*", end="")
        print()


patterns = [
    square,
    right_triangle,
    inverted_right_triangle,
    left_triangle,
    pyramid,
    inverted_pyramid,
    diamond,
    hollow_square,
    hollow_triangle,
    right_aligned_inverted_triangle,
    increasing_decreasing_triangle,
    hollow_pyramid,
    x_pattern,
    plus_pattern,
    z_pattern,
    hollow_diamond,
    hourglass,
    hollow_inverted_triangle,
    butterfly,
    stars_increasing,
]


if __name__ == "__main__":
    for number, pattern in enumerate(patterns, start=1):
        print(f"Q{number}")
        pattern()
        print()
