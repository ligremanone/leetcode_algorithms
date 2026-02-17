from typing import Optional
import json


# https://leetcode.com/problems/remove-linked-list-elements/description/
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

    def __repr__(self):
        arr = []
        head = self
        while head:
            arr.append(head.val)
            head = head.next
        return str(arr)


def stringToIntegerList(input):
    return json.loads(input)


def stringToListNode(input):
    # Generate list from the input
    numbers = stringToIntegerList(input)

    # Now convert that list into linked list
    dummyRoot = ListNode(0)
    ptr = dummyRoot
    for number in numbers:
        ptr.next = ListNode(number)
        ptr = ptr.next

    ptr = dummyRoot.next
    return ptr


def prettyPrintLinkedList(node):
    while node and node.next:
        print(str(node.val) + "->", end="")
        node = node.next

    if node:
        print(node.val)
    else:
        print("Empty LinkedList")


class Solution:
    def removeElements(self, head: Optional[ListNode], val: int) -> Optional[ListNode]:
        ans = []
        while head:
            if head.val != val:
                ans.append(head.val)
            head = head.next
        head = ListNode(ans[0]) if ans else None
        prev = head
        for i in range(1, len(ans)):
            cur = ListNode(ans[i])
            prev.next = cur
            prev = cur
        return head
