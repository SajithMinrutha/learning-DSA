def linear_search(list_items, search_num):
    """
    time complexity: O(n)
    """
    for i in range(len(list_items)):
        if list_items[i] == search_num:
            return i

    return -1


def main():
    list_items = [2, 13, 4, 5, 6, 7, 8, 9, 10]
    search_result = linear_search(list_items, 5)
    if search_result != -1:
        print(f"Found at index {search_result}")
    else:
        print("Not Found")


if __name__ == "__main__":
    main()
