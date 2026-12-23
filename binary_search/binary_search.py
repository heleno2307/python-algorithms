def binary_search(nums:list[int],target:int):
  left, right = 0, len(nums) - 1

  while left <= right:
      middle = (left + right) // 2

      if nums[middle] == target:
          return middle
      elif nums[middle] > target:
          right = middle - 1
      else:
          left = middle + 1
  return -1

if __name__ == "__main__":
    print(binary_search([1,2,4,5,8,10,22],4))