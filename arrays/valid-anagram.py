def is_anagram(s:str, t:str) -> bool:
    if sorted(s) == sorted(t) and len(s) == len(t):
        return True
    return False

if __name__ == "__main__":
    print(is_anagram("ovo","voo"))