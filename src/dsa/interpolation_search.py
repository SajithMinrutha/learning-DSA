def interpolation_search(list_items, search_num):
    """
    time complexity: O(log log n)
    The algorithm works on the principle of probing the position of the required value.
    """
    upper_limit = len(list_items) - 1
    lower_limit = 0
    while (
        lower_limit <= upper_limit
        and search_num <= list_items[upper_limit]
        and search_num >= list_items[lower_limit]
    ):
        mid_point = lower_limit + int(
            (
                float(upper_limit - lower_limit)
                / (list_items[upper_limit] - list_items[lower_limit])
            )
            * (search_num - list_items[lower_limit])
        )
        if list_items[mid_point] == search_num:
            return mid_point
        if list_items[mid_point] < search_num:
            lower_limit = mid_point + 1
        else:
            upper_limit = mid_point - 1
    return -1


def main():
    list_items = [i for i in range(100)]
    search_result = interpolation_search(list_items, 2)
    if search_result != -1:
        print(f"Found at index {search_result}")
    else:
        print("Not Found")


if __name__ == "__main__":
    main()
