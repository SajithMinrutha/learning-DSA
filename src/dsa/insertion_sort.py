from random import randint


def insertion_sort(number_list):
    """Time complexity: O(n^2)"""

    for i in range(1, len(number_list)):
        key = number_list[i]
        j = i - 1

        while j >= 0 and number_list[j] > key:
            number_list[j + 1] = number_list[j]
            j -= 1

        number_list[j + 1] = key

    return number_list


def main():
    number_list = [randint(1, 100) for i in range(100)]
    print(number_list)
    insertion_sort(number_list)
    print(number_list)


if __name__ == "__main__":
    main()
