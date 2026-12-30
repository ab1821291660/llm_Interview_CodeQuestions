




# from collections import defaultdict
# import copy
# # Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
# class Solution:#--------递归--------栈一起使用--------
#     def pathSum(self, root: TreeNode, targetsum: int) -> bool:
#         res = []
#         path = []
#         def backtrace(root):
#             nonlocal res
#             if not root:
#                 return#节点空则返回
#             path.append(root.val)#===================================
#             if not root.left and not root.right:#遇到了叶子节点##===================================
#                 res.append((sum(path),  copy.deepcopy(path)))
#                 return
#             if root.left:#左子树不空
#                 backtrace(root.left)
#             if root.right:#右子树不空
#                 backtrace(root.right)
#             path.pop()#===================================
#         backtrace(root)
#         return [i[1]  for i in res if i[0]==targetsum]
# root = [5,4,8,11,None,13,4,7,2,None,None,5,1]
# targetSum = 22
# print(Solution().pathSum(root,targetSum))#[[5,4,11,2],[5,8,4,5]]
#
#
#

class Solution:
    def reverse_substring(self, text,left, right):
        # left, right = 0, len(text) - 1  ##===================================
        while left < right:
            text[left], text[right] = text[right], text[left]
            left += 1
            right -= 1
        return text
    def reverseWords(self, s: str) -> str:
        text = list(s)
        n = len(text)
        fast = 0
        while fast<n:
            slow = fast
            while fast<n and text[fast] != " ":
                fast +=1
            left = slow
            right = fast-1
            # self.reverse_substring(text, left, right)
            while left < right:
                text[left], text[right] = text[right], text[left]
                left += 1
                right -= 1

            while fast<n and text[fast] != " ":
                fast +=1
        return "".join(text)
print(Solution().reverseWords("Let's take LeetCode contest"))

#
# class Solution:
#     def reverseStr(self, s: str, k=5) -> str:
#         """
#         1. 使用range(start, end, step)来确定需要调换的初始位置
#         2. 对于字符串s = 'abc'，如果使用s[0:999] ===> 'abc'。字符串末尾如果超过最大长度，则会返回至字符串最后一个值，这个特性可以避免一些边界条件的处理。
#         3. 用切片整体替换，而不是一个个替换.
#         """
#         def reverse_substring(text):
#             left, right = 0, len(text) - 1##===================================
#             while left < right:
#                 text[left], text[right] = text[right], text[left]
#                 left += 1
#                 right -= 1
#             return text
#
#         res = list(s)##===================================
#         for cur in range(0, len(s), 2 * k):
#             res[cur: cur + k] = reverse_substring(res[cur: cur + k])
#         return ''.join(res)
# print(Solution().reverseStr("Let's take LeetCode contest"))



