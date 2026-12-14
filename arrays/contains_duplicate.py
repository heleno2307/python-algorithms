def has_duplicate(nums:list[int]) -> bool:
  cache: dict[int, int] = {}

  for n in nums:
      if n in cache:
          return True
      cache[n] = 1

  return False

if __name__ == "__main__":
    print(has_duplicate([1,2,3,4,5,6,6]))