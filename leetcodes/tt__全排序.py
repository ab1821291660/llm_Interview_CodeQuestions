

import  collections
from typing import List
import heapq
from collections import Counter
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================





# 输入：s = "(()"输出：2解释：最长有效括号子串是 "()"
# 输入：s = ")()())"输出：4解释：最长有效括号子串是 "()()"
# 输入：s = ""输出：0
# https://leetcode.cn/problems/longest-valid-parentheses/solution/zui-chang-you-xiao-gua-hao-by-powcai/
class Solution:
    def longestValidParentheses(self, s: str) -> int:
        if not s:
            return 0
        res = 0
        stack = [-1]
        for i in range(len(s)):
            if s[i] == "(":
                stack.append(i)
            else:
                stack.pop()
                if not stack:
                    stack.append(i)
                else:
                    res = max(res,i-stack[-1])
        return res
# s = "(()"
# res = Solution().longestValidParentheses(s)
# print(res)
####===================================================================================================================================
#输入: [1,2,3,3,4,5]输出: True
# 你可以分割出这样两个连续子序列 : 1, 2, 3     3, 4, 5
# 输入: [1,2,3,3,4,4,5,5]输出: True
# 你可以分割出这样两个连续子序列 :
# 1, 2, 3, 4, 5       3, 4, 5
# 输入: [1,2,3,4,4,5]输出: False
# 例如 2， 3， 4， 4， 5， 5， 6
# [[2]]
# [[2, 3]]
# [[2, 3, 4]]
# 4不能后接，前插一行
# [[4], [2, 3, 4]]
# [[4, 5], [2, 3, 4]]
# [[4, 5], [2, 3, 4, 5]]
# [[4, 5, 6], [2, 3, 4, 5]]
# 最后比较是否所有序列长度大于等于3
# class Solution:
#     def isPossible(self, nums: List[int]) -> bool:
#         res = []
#         for n in nums:
#             for v in res:
#                 if n == v[-1] + 1:
#                     v.append(n)
#                     break
#             else:
#                 res.insert(0, [n])
#         return all([len(v) >= 3 for v in res])
# s = [2,3,4,4,5,5,6]#2， 3， 4， 4， 5， 5， 6
# res = Solution().isPossible(s)
# print(res)#True


class Solution:
    def reversePairs(self, nums: List[int]) -> int:
        def merge_sort(l, r):
            if l >= r:  # 终止条件
                return 0
            # 递归划分
            m = (l + r) // 2
            res = merge_sort(l, m) + merge_sort(m + 1, r)
            #
            # 合并阶段
            i, j = l, m + 1
            tmp[l:r + 1] = nums[l:r + 1]
            for k in range(l, r + 1):
                if i == m + 1:
                    nums[k] = tmp[j]
                    j += 1
                elif j == r + 1 or tmp[i] <= tmp[j]:
                    nums[k] = tmp[i]
                    i += 1
                else:
                    nums[k] = tmp[j]
                    j += 1
                    res += m - i + 1  # 统计逆序对
            return res

        tmp = [0] * len(nums)
        return merge_sort(0, len(nums) - 1)
# # 输入：n = 11
# # 输出：0
# s = [7,3,2,6,0,1,5,4]
# res = Solution().reversePairs(s)
# print(res)#17


class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        def lcp(start, end):#0  #2
            if start == end:
                return strs[start]
            mid = (start + end) // 2#1
            lcpLeft, lcpRight = lcp(start, mid),  lcp(mid+1, end)
            minLength = min(len(lcpLeft), len(lcpRight))
            for i in range(minLength):
                if lcpLeft[i] != lcpRight[i]:
                    return lcpLeft[:i]
            return lcpLeft[:minLength]
        return "" if not strs else lcp(0, len(strs)-1)
# s = ["flower","flow","flight"]
# res = Solution().longestCommonPrefix(s)
# print(res)#fl


class Solution:
    def findSubstring(self, s, words):
        from collections import Counter
        if not s or not words:
            return []
        one_word = len(words[0])
        all_len = len(words) * one_word
        words = Counter(words)
        #
        n = len(s)
        res = []
        for i in range(0, n - all_len + 1):
            tmp = s[i:i+all_len]
            c_tmp = []
            for j in range(0, all_len, one_word):
                c_tmp.append(tmp[j:j+one_word])
            if Counter(c_tmp) == words:
                res.append(i)
        return res
# s = "barfoothefoobarman"
# words = ["foo","bar"]
# print(Solution().findSubstring(s,  words))





# class Solution:
#     def kthSmallest(self, matrix: List[List[int]], k: int) -> int:
#         n = len(matrix)
#         pq = [(matrix[i][0], i, 0) for i in range(n)]
#         heapq.heapify(pq)
#
#         ret = 0
#         for i in range(k - 1):
#             num, x, y = heapq.heappop(pq)
#             if y != n - 1:
#                 heapq.heappush(pq, (matrix[x][y + 1], x, y + 1))
#
#         return heapq.heappop(pq)[0]
# matrix = [[1 ,5, 9],
#           [10,11,13],
#           [12,13,15]]
# k = 8
# # matrix = [[-5]]
# # k = 1
# print(Solution().kthSmallest(matrix, k))




class Solution:#方法一前缀表统一减一
    def strStr(self, haystack: str, needle: str) -> int:
        a=len(needle)#6
        b=len(haystack)#10
        if a==0:
            return 0
        next=self.getnext(a,needle)##===================================
        print(next)#[-1, 0, -1, 0, 1, -1]##===================================
        p=-1
        for j in range(b):#j==0  1  2  3  4  5    6  7  8  9
            while p>=0 and needle[p+1]!=haystack[j]:
                p=next[p]  #p==0  1  2  3  4  1=2  3  4  5
            #
            #
            if needle[p+1]==haystack[j]:
                p+=1
            if p==a-1:
                return j-a+1
        return -1
    def getnext(self,a,needle):#6  "aabaaf"
        next=['' for i in range(a)]#6==['', '', '', '', '', '']
        k=-1
        next[0]=k
        for i in range(1,len(needle)):#i--====1--2--3--4--5##===================================
            while (k>-1 and needle[k+1]!=needle[i]):
                k=next[k]
            if needle[k+1]==needle[i]:#i--====1--2--3--4--5##===================================
                k+=1                  #k==-1  0  -1  0  1  0=-1
            next[i]=k             #next==[-1  0  -1  0  1  -1]
        return next
class Solution2:#方法二前缀表统一不减一
    def strStr(self, haystack: str, needle: str) -> int:
        a=len(needle)#6
        b=len(haystack)#10
        if a==0:
            return 0
        i=j=0
        next=self.getnext(a,needle)#6  "aabaaf"##===================================
        print(next)#[-1, 0, 1, 0, 1, 2]##===================================
        while(i<b and j<a):
            if j==-1 or needle[j]==haystack[i]:
                i+=1     #i==0  1  2  3  4  5    6  7  8  9
                j+=1     #j==0  1  2  3  4  5=2  3  4  5  6
            else:
                j=next[j]
        #
        #
        if j==a:
            return i-j
        else:
            return -1
    def getnext(self,a,needle):#6  "aabaaf"
        next=['' for i in range(a)]#6==['', '', '', '', '', '']
        k=-1
        next[0]=k
        j=0
        while(j<a-1):#5==0-1-2-3-4
            if k==-1 or needle[k]==needle[j]:
                k+=1
                j+=1
                next[j]=k
            else:         #j==0  1  2        3  4  5
                k=next[k] #k==-1  0  1=0=-1  0  1  2
        return next  #next==[-1  0  1       0  1  2]
# haystack = "aabaabaafa"
# needle = "aabaaf"
# print(Solution().strStr(haystack, needle))#3
class Solution:#2==前缀表（不减一）
    def repeatedSubstringPattern(self, s: str) -> bool:#"abab"
        if len(s) == 0:
            return False
        nxt = [0] * len(s)#[0, 0, 0, 0]
        self.getNext(nxt, s)#"abab"##===================================
        print(nxt)#[0, 0, 1, 2]##===================================
        if nxt[-1] != 0    and len(s)  %(len(s)  -nxt[-1]) == 0:
            return True
        return False
    def getNext(self, nxt, s):##[0, 0, 0, 0] #"abab"
        nxt[0] = 0
        j = 0
        for i in range(1, len(s)):#i--====1--2--3
            while j > 0 and s[i] != s[j]:
                j = nxt[j-1]
            if s[i] == s[j]:
                j += 1             #j==0  0  1  2
            nxt[i] = j
        return nxt             #nxt==[0, 0, 1, 2]
class Solution:#1==前缀表统（减一）O(n)----O(n)
    def repeatedSubstringPattern(self, s: str) -> bool:
        if len(s) == 0:
            return False
        nxt = [0] * len(s)
        self.getNext(nxt, s)##===================================
        print(nxt)#[-1, -1, 0, 1]##===================================
        if nxt[-1] != -1    and len(s)  %(len(s)  -(nxt[-1]+1)) == 0:
            return True
        return False
    def getNext(self, nxt, s):
        nxt[0] = -1
        j = -1
        for i in range(1, len(s)):
            while j >= 0 and s[i] != s[j + 1]:
                j = nxt[j]
            if s[i] == s[j + 1]:
                j += 1
            nxt[i] = j
        return nxt
# haystack = "abab"
# print(Solution().repeatedSubstringPattern(haystack))#True

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid or not grid[0]:
            return 0
        m, n = len(grid), len(grid[0])
        def dfs(i,j):##===================================
            # if not 0<=i<m or not 0<=j<n or \
            #         viewed[i][j]==1 or grid[i][j]=='0':
            #     return 0
            # if i < 0 or i >= m or j < 0 or j >= n or grid[i][j]=='0':
            if (not 0<=i<m) or (not 0<=j<n) or grid[i][j]=='0':
                return None
            grid[i][j] = 0####2
            for a,b in [(0,1),(0,-1),(1,0),(-1,0)]:
                dfs(i+a,j+b)##===================================
        #
        #
        cnt = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == '1':
                    cnt+=1
                    dfs(i, j)##===================================
        return cnt
haystack = [
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"]
]
print(Solution().numIslands(haystack))#True



