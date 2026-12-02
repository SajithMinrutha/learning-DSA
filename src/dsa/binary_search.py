def binary_search(list_items, search_num):
    """
    Time complexity:
        Best case: O(1)
        Worst case: O(log n)
    """
    upper_limit = len(list_items) - 1
    lower_limit = 0
    while lower_limit <= upper_limit:
        middle = (upper_limit + lower_limit) // 2
        if list_items[middle] == search_num:
            return middle
        elif list_items[middle] < search_num:
            lower_limit = middle + 1
        else:
            upper_limit = middle - 1
    return -1


def main():
    list_items = [i for i in range(100)]
    search_result = binary_search(list_items, 5)
    if search_result != -1:
        print(f"Found at index {search_result}")
    else:
        print("Not Found")


if __name__ == "__main__":
    main()
