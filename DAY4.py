class ListNode:
    def __init__(self, val=0):
        self.val = val
        self.next = None

class ReverseLinkedListSolution:
    def reverseList(self, head):
        prev = None
        curr = head

        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node

        return prev


class MergeTwoSortedListsSolution:
    def mergeTwoLists(self, list1, list2):
        dummy = ListNode()
        current = dummy

        while list1 and list2:
            if list1.val <= list2.val:
                current.next = list1
                list1 = list1.next
            else:
                current.next = list2
                list2 = list2.next

            current = current.next

        if list1:
            current.next = list1
        else:
            current.next = list2

        return dummy.next


class AddTwoNumbersSolution:
    def addTwoNumbers(self, l1, l2):
        dummy = ListNode()
        current = dummy
        carry = 0

        while l1 or l2 or carry:

            x = l1.val if l1 else 0
            y = l2.val if l2 else 0

            total = x + y + carry
            carry = total // 10

            current.next = ListNode(total % 10)
            current = current.next

            if l1:
                l1 = l1.next

            if l2:
                l2 = l2.next

        return dummy.next

head = ListNode(1)
head.next = ListNode(2)
head.next.next = ListNode(3)
head.next.next.next = ListNode(4)
head.next.next.next.next = ListNode(5)


obj1 = ReverseLinkedListSolution()
new_head = obj1.reverseList(head)
print("Reversed Linked List:")
while new_head:
    print(new_head.val, end=" ")
    new_head = new_head.next
print("\n")


######################
list1 = ListNode(1)
list1.next = ListNode(2)
list1.next.next = ListNode(4)
list2 = ListNode(1)
list2.next = ListNode(3)
list2.next.next = ListNode(4)

obj2 = MergeTwoSortedListsSolution()

merged = obj2.mergeTwoLists(list1, list2)

print("Merged Linked List:")
while merged:
    print(merged.val, end=" ")
    merged = merged.next
print("\n")


##########################3
l1 = ListNode(2)
l1.next = ListNode(4)
l1.next.next = ListNode(3)
l2 = ListNode(5)
l2.next = ListNode(6)
l2.next.next = ListNode(4)

obj3 = AddTwoNumbersSolution()
result = obj3.addTwoNumbers(l1, l2)
print("Sum Linked List:")
while result:
    print(result.val, end=" ")
    result = result.next
print()