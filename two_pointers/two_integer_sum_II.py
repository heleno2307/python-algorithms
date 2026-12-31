
def search(numbers:list[int],item:int,left:int,right:int): # Binary Search
    low, high = left + 1, right

    while low < high:
        middle = (low + high) // 2

        if numbers[middle] < item:
            # Middle is too small, so discard it and everything to its left
            low = middle + 1
        else:
            # Middle could be the answer, so keep it and discard everything to its right
            high = middle
    return low


def two_sum(numbers:list[int],target:int) -> list[int]:
    left, right = 0, len(numbers) - 1

    while left < right:
        total = numbers[left] + numbers[right]

        if total == target:
            return [left + 1, right + 1]

        if total < target:
            left = search(numbers, target - numbers[right],left,right)
        else:
            # Move right to the last number that is <= target - numbers[left]
            right = search(numbers, target - numbers[left] + 1, left, right) - 1
    return []

if __name__ == "__main__":
    print(two_sum([1,2,3,4,5,6,10,20],5))