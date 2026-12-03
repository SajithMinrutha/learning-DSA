from random import randint


def bubble_sort(number_list):
    """time complexity: O(n^2)"""
    for i in range(len(number_list)):
        for j in range(len(number_list) - 1 - i):
            if number_list[j] > number_list[j + 1]:
                number_list[j], number_list[j + 1] = number_list[j + 1], number_list[j]
    return number_list


def main():
    number_list = [randint(1, 100) for i in range(100)]
    print(number_list)
    bubble_sort(number_list)
    print(number_list)


if __name__ == "__main__":
    main()
