def three_sum(nums: list[int]) -> list[list[int]]:
    nums.sort()
    output = []

    for i in range(len(nums)):
        # Avoid duplicate first elements
        if i - 1 >= 0 and nums[i] == nums[i - 1]:
            continue

        l, r = i + 1, len(nums) - 1

        while l < r:
            sum_pointers =  nums[l] + nums[r] + nums[i]

            if sum_pointers < 0:
                l += 1
            elif sum_pointers > 0:
                r -= 1
            else:
                output.append([nums[i], nums[l], nums[r]])

                l += 1
                r -= 1

                # Skip duplicate values
                while l < r and nums[l] == nums[l - 1]:
                    l += 1

                while l < r and nums[r] == nums[r + 1]:
                    r -= 1
    return output

if __name__ == "__main__":
    print(three_sum([-4,-1,-1,0,1,2]))