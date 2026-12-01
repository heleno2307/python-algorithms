def has_duplicate(nums: list[int]) -> bool:
    with_out_duplicates:set[int] = set(nums)

    if len(with_out_duplicates) == len(nums):
        return False

    return True

if __name__ == "__main__":
    print(has_duplicate([1, 2, 3,3]))

