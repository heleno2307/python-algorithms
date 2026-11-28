def two_sum(nums: list[int], target: int) -> list[int]:
    output = []
    cache:dict[int,int] = {}

    for i in range(len(nums)):
        complemet = target - nums[i]

        if complemet in cache:
            return [cache[complemet],i]
        else:
            cache[nums[i]] = i

    return output

if __name__ == "__main__":
    print(two_sum([ 4, 5, 6], 10))