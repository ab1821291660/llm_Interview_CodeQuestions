from typing import List
import sys







####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
# def maxlonger(text1, text2):
#     m = len(text1)
#     n = len(text2)
#     dp = [[0]*(n+1) for _ in range(m+1)]
#     output = ""
#     for i in range(1,m+1):
#         for j in range(1,n+1):
#             if text1[i-1] == text2[j-1]:
#                dp[i][j] = dp[i-1][j-1] + 1
#                output += text1[i-1]
#             else:
#                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
#     return output
# text1 = "abc"
# text2 = "ac"
# output = maxlonger(text1, text2)
# print(output)


# # 最长公共子串：两个字符串中连续相等的最长子串(必须子串连续)
# def LCstring(A,B):####print(LCS("helloworld","loop"))#10  #4
#     dp = [[0 for i in range(len(B)+1)] for j in range(len(A)+1)]####4+1-10+1
#     result = 0##===================================
#     index = 0
#     for i in range(1,len(A)+1):####loop####4+1
#         for j in range(1,len(B)+1):####helloworld####10+1
#             if  A[i-1] == B[j-1]:
#                 dp[i][j] = dp[i-1][j-1]+1
#                 if result < dp[i][j]:##===================================
#                     index = i##===================================
#                 result = max(result,dp[i][j])
#     string = A[index - result:index]##===================================
#     print(result)#2
#     print(index)#5
#     return dp,result,    string##===================================
# print(LCstring("helloworld","loop"))
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
# # Definition for singly-linked list.
# # class ListNode:
# #     def __init__(self, val=0, next=None):
# #         self.val = val
# #         self.next = next
# class ListNode:
#     def __init__(self,val,next=None):
#         if isinstance(val,int):
#             self.val = val
#             self.next = next
#         elif isinstance(val,list):
#             self.val = val[0]
#             self.next = None
#             head = self
#             for i in range(1,len(val)):
#                 node = ListNode(val[i])
#                 head.next = node
#                 head = head.next
#
# class Solution:
#     # def reverseList(self, head: ListNode) -> ListNode:
#     #     pre = None
#     #     cur = head
#     #     while(cur!=None):
#     #         temp = cur.next #保存一下 cur的下一个节点，因为接下来要改变cur->next
#     #         cur.next = pre #反转
#     #         #
#     #         pre = cur
#     #         cur = temp
#     #     return pre
#     def reverseListNode(self,head:ListNode,tail:ListNode):
#         #反转子链表
#         prev = tail.next
#         current = head
#         while prev != tail:
#             next = current.next
#             current.next = prev
#             prev = current
#             current = next
#         return tail,head
#
#     def reverseKGroup(self, head: ListNode, k: int) -> ListNode:
#         # dummy_head = ListNode(next = head)
#         dummy_head = ListNode(0)
#         dummy_head.next = head
#         prev =dummy_head
#
#         while head:
#             tail = prev
#             for i in range(k):
#                 tail = tail.next
#                 if not tail:
#                     return dummy_head.next
#             next = tail.next
#             #反转子链表
#             head,tail = self.reverseListNode(head,tail)
#             #更新节点的指向
#             prev.next = head
#             tail.next = next
#             #处理后面的子链表
#             prev = tail
#             head = tail.next
#         return dummy_head.next
# l = [1,2,3,4,5]
# list_node = ListNode(l)
# reve_node = Solution().reverseKGroup(list_node,2)
# while reve_node:
#     print(reve_node.val)
#     reve_node = reve_node.next
# print(Solution().reverseKGroup(,))##===================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
# class Solution:#1==前缀表统（减一）O(n)----O(n)##===================================##===================================##===================================##===================================
#     def repeatedSubstringPattern(self, s: str) -> bool:
# # haystack = "abab"
# haystack = "abcabcabcabc"
# print(Solution().repeatedSubstringPattern(haystack))#True




# class TreeNode:
#     def __init__(self, val):
#         self.val = val
#         self.left = None
#         self.right = None
# def lowest_common_ancestor(root, p, q):
#     if not root:
#         return None
#     if root.val == p.val or root.val == q.val:
#         return root
#     left_lca = lowest_common_ancestor(root.left, p, q)
#     right_lca = lowest_common_ancestor(root.right, p, q)
#     if left_lca and right_lca:
#         return root
#     elif left_lca:
#         return left_lca
#     elif right_lca:
#         return right_lca
#     else:
#         return None
#     # return None
# # # Example usage:
# # # Construct the binary tree
# # root = TreeNode(3)
# # root.left = TreeNode(5)
# # root.right = TreeNode(1)
# # root.left.left = TreeNode(6)
# # root.left.right = TreeNode(2)
# # root.right.left = TreeNode(0)
# # root.right.right = TreeNode(8)
# # root.left.right.left = TreeNode(7)
# # root.left.right.right = TreeNode(4)
# #
# # p = root.left
# # q = root.right
# # lca = lowest_common_ancestor(root, p, q)
# # print("Lowest Common Ancestor of", p.val, "and", q.val, ":", lca.val)  # Output: 3
#
#
# s1 = TreeNode(1)
# s2 = TreeNode(2)
# s3 = TreeNode(3)
# s4 = TreeNode(4)
# s1.left = s2
# s1.right = s3
# s3.right = s4
#
# p = s2
# q = TreeNode(5)
# lca = lowest_common_ancestor(s1, p, q)
# print(lca)
# print(lca.val)

# class Solution:#----小顶堆k
#     def findKthLargest(self, nums: List[int], k: int) -> int:
#         heapq = Heap()
#         heap = []
#         for num in nums:
#             heapq.push(num)
#             if len(heap) > k:
#                heapq.pop(heap)
#         return heap[0]####heapq.heappop(heap)
# nums = [1,1,1,2,2,3]
# k = 2
# print(Solution().findKthLargest(nums, k))#True
# wordDictionary =  WordDictionary()
# wordDictionary.addWord("bad")
# wordDictionary.addWord("dad")
# wordDictionary.addWord("mad")
# print(wordDictionary.search("pad"))# // 返回 False
# wordDictionary.search("bad")#  // 返回 True
# wordDictionary.search(".ad")#  // 返回 True
# wordDictionary.search("b..")#  // 返回 True



