from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def reverse_list(head:Optional[ListNode]) -> Optional[ListNode]:
    pointer1, pointer2 = None, None

    while head:
        pointer2 =  head.next
        head.next = pointer1
        pointer1 = head
        head = pointer2


    return pointer1


if __name__ == "__main__":
    d = ListNode(4)
    c = ListNode(3,d)
    b = ListNode(2,c)
    a = ListNode(1,b)

    reverse_list(a)