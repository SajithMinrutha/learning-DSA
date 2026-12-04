"""from random import randint


def merge_sort(number_list):
    length = len(number_list)
    if length <= 1:
        return
    middle = length // 2
    left_array = []
    right_array = []
    for i in range(middle):
        left_array.append(number_list[i])
    for i in range(middle, length):
        right_array.append(number_list[i])
    merge_sort(left_array)
    merge_sort(right_array)
    merge(left_array, right_array, number_list)


def merge(left_array, right_array, number_list):
    left_size = len(number_list) // 2
    right_size = len(number_list) - left_size
    l = 0
    r = 0
    i = 0
    while l < left_size and r < right_size:
        if left_array[l] < right_array[r]:
            number_list[i] = left_array[l]
            i += 1
            l += 1
        else:
            number_list[i] = right_array[i]
            i += 1
            l += 1
    while l < left_size:
        number_list[i] = left_array[l]
        i += 1
        l += 1
    while r < right_size:
        number_list[i] = right_array[l]
        i += 1
        l += 1


def main():
    number_list = [randint(1, 100) for i in range(100)]
    print(number_list)
    merge_sort(number_list)


if __name__ == "__main__":
    main()
"""
