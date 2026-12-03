def top_k_frequent_elements(nums:list[int], k:int) -> list[int]:
    cache:dict[int,int] = dict()

    for num in nums:
       cache[num] = cache.get(num,0) + 1 # Popula o cache de maneira eficiente

    return sorted(cache, key=lambda key: cache[key],reverse=True)[:k]

if __name__ == "__main__":
    print(top_k_frequent_elements([3,0,1,0],1))