from typing import Optional
import json


# https://leetcode.com/problems/palindrome-linked-list/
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
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        first_half_end = self.find_middle(head)
        second_half_start = self.reverse_list(first_half_end.next)
        result = self.check_palindrome(head, second_half_start)
        first_half_end.next = self.reverse_list(second_half_start)
        return result

    def find_middle(self, head: ListNode) -> ListNode:
        slow = head
        fast = head
        while fast and fast.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
        return slow

    def reverse_list(self, head: ListNode) -> ListNode:
        prev, cur = None, head
        while cur:
            tmp_next = cur.next
            cur.next = prev
            prev = cur
            cur = tmp_next
        return prev

    def check_palindrome(self, head1: ListNode, head2: ListNode) -> bool:
        while head1 and head2:
            if head1.val != head2.val:
                return False
            head1 = head1.next
            head2 = head2.next
        return True


head = stringToListNode("[1,2,3,4,3,2,1]")
a = Solution()
print(a.isPalindrome(head))
