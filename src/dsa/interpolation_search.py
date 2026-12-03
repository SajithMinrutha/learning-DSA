def interpolation_search(list_items, search_num):
    """
    Time complexity:
        Average: O(log(log n)) for uniformly distributed data
        Best: O(1)
        Worst: O(n)

    estimating the position
    of the required value.
    """

    upper_limit = len(list_items) - 1
    lower_limit = 0

    while (
        lower_limit <= upper_limit
        and search_num <= list_items[upper_limit]
        and search_num >= list_items[lower_limit]
    ):
        probe = lower_limit + int(
            (
                float(upper_limit - lower_limit)
                / (list_items[upper_limit] - list_items[lower_limit])
            )
            * (search_num - list_items[lower_limit])
        )

        if list_items[probe] == search_num:
            return probe

        if list_items[probe] < search_num:
            lower_limit = probe + 1
        else:
            upper_limit = probe - 1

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
