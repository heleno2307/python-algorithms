import re

def is_palindrome(s:str)->bool:
    s = re.sub(r"[^a-zA-Z0-9]", "", s).lower()

    pointer1 = 0
    pointer2 = len(s) - 1

    while pointer1 < pointer2:

        if s[pointer1] != s[pointer2]:
            return False

        pointer1 += 1
        pointer2 -= 1

    return True



if __name__ == "__main__":
    print(is_palindrome("Was it a car or a cat I saw?"))