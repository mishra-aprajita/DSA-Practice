class Solution:
    def getLength(self, head):
        count = 0

        while head is not None:
            count += 1
            head = head.next

        return count