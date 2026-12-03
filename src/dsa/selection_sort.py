from random import randint


def selection_sort(number_list):
    """Time complexity: O(n^2)"""

    for i in range(len(number_list)):
        min_index = i

        for j in range(i + 1, len(number_list)):
            if number_list[min_index] > number_list[j]:
                min_index = j

        number_list[i], number_list[min_index] = number_list[min_index], number_list[i]

    return number_list


def main():
    number_list = [randint(1, 100) for i in range(100)]
    print(number_list)
    selection_sort(number_list)
    print(number_list)


if __name__ == "__main__":
    main()
