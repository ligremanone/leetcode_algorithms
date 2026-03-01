from typing import Optional
import json


# https://leetcode.com/problems/remove-nodes-from-linked-list/
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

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
    def removeNodes(self, head: Optional[ListNode]) -> Optional[ListNode]:
        new_head = self.reverse_list(head)
        dummy = ListNode(None, new_head)
        prev1, cur = dummy, new_head
        max_node = 0
        while cur:
            max_node = max(max_node, cur.val)
            if cur.val < max_node:
                prev1.next = cur.next
            else:
                prev1 = cur
            cur = cur.next
        return self.reverse_list(dummy.next)

    def reverse_list(self, head: ListNode) -> ListNode:
        prev, cur = None, head
        while cur:
            tmp_next = cur.next
            cur.next = prev
            prev = cur
            cur = tmp_next
        return prev


head = stringToListNode("[5,2,13,3,8]")
a = Solution()
print(a.removeNodes(head))
