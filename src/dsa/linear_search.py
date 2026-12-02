def linear_search(list_items, search_num):
    """
    Linear search algorithm
    O(n)
    """
    for i in range(len(list_items)):
        if list_items[i] == search_num:
            return i

    return -1


def main():
    list_items = [num for num in range(1, 11)]
    search_result = linear_search(list_items, 5)
    if search_result != -1:
        print(f"Found at index {search_result}")
    else:
        print("Not Found")


if __name__ == "__main__":
    main()
