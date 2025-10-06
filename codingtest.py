
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def mergeKLists(self, lists):
        if not lists or len(lists) == 0:
            return None
        return self.mergeHelper(lists, 0, len(lists) - 1)
    
    def mergeHelper(self, lists, left, right):
        if left == right:
            return lists[left]
        if left < right:
            mid = (left + right) // 2
            l1 = self.mergeHelper(lists, left, mid)
            l2 = self.mergeHelper(lists, mid + 1, right)
            return self.mergeTwoLists(l1, l2)
        return None

    def mergeTwoLists(self, l1, l2):
        dummy = ListNode(0)
        tail = dummy

        while l1 and l2:
            if l1.val < l2.val:
                tail.next = l1
                l1 = l1.next
            else:
                tail.next = l2
                l2 = l2.next
            tail = tail.next
        
        tail.next = l1 or l2
        return dummy.next



def buildList(arr):
    dummy = ListNode(0)
    curr = dummy
    for num in arr:
        curr.next = ListNode(num)
        curr = curr.next
    return dummy.next


def printList(head):
    result = []
    while head:
        result.append(head.val)
        head = head.next
    print(result)



if __name__ == "__main__":
    lists = [
        buildList([1, 4, 5]),
        buildList([1, 3, 4]),
        buildList([2, 6])
    ]


    s = Solution()
    merged_head = s.mergeKLists(lists)

    print("Merged Linked List:")
    printList(merged_head)
