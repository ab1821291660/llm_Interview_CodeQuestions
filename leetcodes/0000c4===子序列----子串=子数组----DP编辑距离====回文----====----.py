from typing import List
import collections.deque
import sys


####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
def 子序列xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
# 673. 最长递增子序列的个数
# 给定一个未排序的整数数组 nums ， 返回最长递增子序列的个数 。
# 注意 这个数列必须是--严格递增的--大于。
# 输入: [1,3,5,4,7]输出: 2
# 解释: 有两个最长递增子序列，分别是 [1, 3, 4, 7] 和[1, 3, 5, 7]。
# 输入: [2,2,2,2,2]输出: 5
# 解释: 最长递增子序列的长度是1，并且存在5个子序列的长度为1，因此输出5。
class Solution:
    def findNumberOfLIS(self, nums) -> int:
        size = len(nums)
        if size<= 1:
            return size
        dp = [1 for i in range(size)]
        count = [1 for i in range(size)]
        maxCount = 0
        for i in range(1, size):
            for j in range(i):
                if nums[i] > nums[j]:
                    if dp[j]+1 > dp[i]:
                        #dp[i] = dp[j] + 1##===================================
                        count[i] = count[j]
                    elif dp[j]+1 == dp[i]:
                        ####dp[i] = dp[j] + 1##===================================
                        count[i] += count[j]
                    dp[i] = max(dp[i], dp[j]+1)##===================================##===================================
                if dp[i] > maxCount:
                    maxCount = dp[i]
        #
        #
        result = 0
        for i in range(size):
            if maxCount == dp[i]:
                result += count[i]
        return result
nums = [1,3,5,4,7]#dp==[1, 2, 3, 3, 4]    #count==[1, 1, 1, 1, 2]
print(Solution().findNumberOfLIS(nums))#[3, 3, 5, 5, 6, 7]
#
#
#
#
# 128. 最长连续序列====#最长连续+1子序列
# 给定一个未排序的整数nums ，找出数字连续的最长序列的长度。
# （不要求序列元素在原数组中连续）
# 请你设计并实现时间复杂度为 O(n) 的算法解决此问题。
# 输入：nums = [100,4,200,1,3,2]  输出：4[1, 2, 3, 4]。它的长度为 4。
# 输入：nums = [0,3,7,2,5,8,4,6,0,1]输出：9
class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums.sort()
        if len(nums) == 0:
            return 0
        dp = [1] * len(nums)
        #result = 1
        for i in range(1, len(nums)):#for i in range(len(nums))
            for j in range(i):
                if nums[i] == nums[j]+1:##===================================
                    dp[i] = max(dp[i],    dp[j]+1)
            #result = max(result, dp[i])####max##===================================
        print(dp)
        return max(dp)#result#
    # class Solution:
    #     def longestConsecutive(self, nums: List[int]) -> int:
    #          nums.sort()
    #          num2len = {}
    #          maxv = 0
    #          for num in nums:
    #              if num not in num2len:
    #                  left_len = num2len.get(num-1,0)
    #                  cur_len = left_len + 1
    #                  num2len[num] = cur_len
    #                  if maxv < cur_len:
    #                      maxv = cur_len
    #          return maxv
# 300最长上升子序列：最长的严格递增的子序列的长度（不要求连续）
#给你一个整数数组 nums ，找到其中最长严格递增子序列的长度。
# 子序列是由数组派生而来的序列，删除（或不删除）数组中的元素而不改变其余元素的顺序。例如，[3,6,2,7] 是数组 [0,3,1,6,2,2,7] 的子序列。
#
#在坐标小于当前元素的数组扫描，在值小于当前元素的集合中选出最大值即为当前元素处的最大子序列。
#你算法的时间复杂度应该为 O(n2) 。
#你能将算法的时间复杂度降低到 O(n log n) 吗?
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:####[1,3,2,5,1,6]
        if len(nums) <= 1:
            return len(nums)#if not nums: ####return 0
        dp = [1] * len(nums)#[1 for _ in range(len(nums))]
        result = 1
        for i in range(1, len(nums)):#for i in range(len(nums))
            for j in range(i):
                if nums[i] > nums[j]:##===================================
                    dp[i] = max(dp[i],    dp[j] + 1)
            result = max(result, dp[i])####max##===================================
        # print(dp)  ####[1, 2, 2, 3, 1, 4
        return result#max(dp)
####动态数组优化
####动态数组优化
# class Solution:
#     def lengthOfLIS(self, nums: List[int]) -> int:####[1,3,2,5,1,6]
#         if len(nums) <= 1:
#             return len(nums)#if not nums: ####return 0
#         result = [1] * len(nums)#[1 for _ in range(len(nums))]
#         for i in range(1, len(nums)):#for i in range(len(nums))
#             tem = []
#             for j in range(i):
#                 if nums[i] > nums[j]:
#                     tem.append(result[j])
#             if tem:
#                 result[i] = max(tem) + 1#max##===================================
#         return max(result)#max(dp)#max##===================================
print(Solution.lengthOfLIS([1,3,2,5,1,6]))
####
# def lengthOfLIS(nums):
#     if nums == []: return 0
#     length = len(nums)
#     # 暂存查找到的子序列
#     dp = [1 for _ in range(length)]
#     lis = 0  # 增长子串的长度
#     for n in nums:
#         # 利用二分查找法来搜索子序列
#         left = 0
#         right = lis
#         while left < right:
#             mid = (left + right) // 2
#             if dp[mid] < n:
#                 left = mid + 1
#             else:
#                 right = mid
#         if left == lis: lis += 1
#         dp[left] = n
#     return lis

print("##===================================##===================================")
# 1143最长公共子序列：两个数组中最长的相等的子序列（不要求连续）
#给定两个字符串 text1 和 text2，返回这两个字符串的最长 公共子序列 的长度。如果不存在 公共子序列 ，返回 0 。
#一个字符串的 子序列 是指这样一个新的字符串：它是由原字符串在不改变字符的相对顺序的情况下删除某些字符（也可以不删除任何字符）后组成的新字符串。
# 例如，"ace" 是 "abcde" 的子序列，但 "aec" 不是 "abcde" 的子序列。
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m = len(text1)
        n = len(text2)
        dp = [[0 for _ in range(n+1)] for _ in range(m+1)]#dp = [[0]*n for _ in range(m)]
        output = ""
        for i in range(1, m+1):
            for j in range(1, n+1): # 开始列出状态转移方程
                if text1[i-1] == text2[j-1]:
                    dp[i][j] = dp[i-1][j-1]+1 ##==================================
                    output += text1[i-1]
                else:
                    dp[i][j] = max(dp[i-1][j],    dp[i][j-1])##==================================
        print(output)
        return dp[-1][-1]#dp[m][n] #output
# 1035. 不相交的线
class Solution:
    def maxUncrossedLines(self, A: List[int], B: List[int]) -> int:
        dp = [[0]*(len(B)+1) for _ in range(len(A)+1)]
        for i in range(1, len(A)+1):
            for j in range(1, len(B)+1):
                if A[i-1] == B[j-1]:
                    dp[i][j] = dp[i-1][j-1] + 1
                else:
                    dp[i][j] = max(dp[i-1][j], dp[i][j-1])
        return dp[-1][-1]
# def LCS(string1,string2):####print(LCS("helloworld","loop"))####https://blog.csdn.net/weixin_42462804/article/details/104813182
#     len2 = len(string2)####4
#     len1 = len(string1)####10
#     res = [[0 for i in range(len1+1)] for j in range(len2+1)]####4+1-10+1
#     ####
#     for i in range(1,len2+1):####loop####4+1
#         for j in range(1,len1+1):####helloworld####10+1
#             if string2[i-1] == string1[j-1]:
#                 res[i][j] = res[i-1][j-1]+1##===================================
#             else:
#                 res[i][j] = max(res[i-1][j],    res[i][j-1])##===================================
#     #return res,res[-1][-1]
#     ####
#     string=""
#     i=len(string2);####4####loop
#     j=len(string1);####10####helloworld
#     while (i > 0) & (j > 0):  #一开始我不知道加（）逻辑错误
#         #开始从1开始，到len2+1结束
#         print(i,j)
#         if string2[i-1] == string1[j-1]:
#             string=string+string2[i-1]####3====ool
#             i=i-1
#             j=j-1
#         else:
#             if res[i][j-1]<res[i-1][j]:
#                 i=i-1
#             elif res[i][j-1]>res[i-1][j]:
#                 j=j-1
#             else:
#                 i=i-1
#     return res,res[-1][-1],  string[::-1]#倒序输出
# print(LCS("helloworld","loop"))
# 输出：
# 4 10
# 3 10
# 3 9
# 3 8
# 3 7
# 2 6
# 2 5
# 1 4
# ([[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
#   [0, 0, 0, 1, 1, 1, 1, 1, 1, 1, 1],
#   [0, 0, 0, 1, 1, 2, 2, 2, 2, 2, 2],
#   [0, 0, 0, 1, 1, 2, 2, 3, 3, 3, 3],
#   [0, 0, 0, 1, 1, 2, 2, 3, 3, 3, 3]],====3, ===='loo')
####
# class LCS:
#     def findLCS(self, A, n, B, m):
#         dp1 = [0 for i in range(n)] #
#         for i in range(m):
#             dp2 = [0 for each in range(n)]
#             for j in range(n):
#                 if B[i] == A[j]:
#                     dp2[j] = dp1[j-1]+1 if j>0 else 1
#                 else:
#                     dp2[j] = max(dp2[j-1],dp1[j]) if j>0 else dp1[j]
#             dp1 = dp2
#         return dp2[-1]




####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
def 编辑距离xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
#392. 判断子序列
#给定字符串 s 和 t ，判断 s 是否为 t 的子序列。
# 字符串的一个子序列是原始字符串删除一些（也可以不删除）字符而不改变剩余字符相对位置形成的新字符串。（例"ace"是"abcde"的一个子序列，而"aec"不是）。
# 示例 1：
# 输入：s = "abc", t = "ahbgdc"
# 输出：true
class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        dp = [[0]*(len(t)+1) for _ in range(len(s)+1)]
        for i in range(1, len(s)+1):
            for j in range(1, len(t)+1):
                if s[i-1] == t[j-1]:
                    dp[i][j] = dp[i-1][j-1]    +1##===================================
                else:
                    dp[i][j] = dp[i][j-1]##===================================
        if dp[-1][-1] == len(s):
            return True
        return False
class Solution:##----双指针法----
    def isSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        i = j = 0
        while i < n and j < m:
            if s[i] == t[j]:
                i += 1
            j += 1
        return i == n


#115. 不同的子序列
# 给定一个字符串 s 和一个字符串 t ，计算在 s 的子序列中 t 出现的个数。
# 字符串的一个 子序列 是指，通过删除一些（也可以不删除）字符且不干扰剩余字符相对位置所组成的新字符串。（例"ACE" 是 "ABCDE" 的一个子序列，而 "AEC" 不是）
# 题目数据保证答案符合 32 位带符号整数范围。
# 示例 1：
# 输入：s = "rabbbit", t = "rabbit"
# 输出：3 如下图所示, 有 3 种可以从 s 中得到 "rabbit" 的方案。
class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        dp = [[0] * (len(t)+1) for _ in range(len(s)+1)]
        for i in range(len(s)+1):
            dp[i][0] = 1##===================================
        # for j in range(1, len(t)+1):
        #     dp[0][j] = 0##===================================
        for i in range(1, len(s)+1):
            for j in range(1, len(t)+1):
                if s[i-1] == t[j-1]:
                    dp[i][j] = dp[i-1][j-1] + dp[i-1][j]##===================================
                else:
                    dp[i][j] = dp[i-1][j]##===================================
        return dp[-1][-1]
#583. 两个字符串的删除操作
# 给定两个单词 word1 和 word2，找到使得 word1 和 word2 相同所需的最小步数，每步可以删除任意一个字符串中的一个字符。
# 示例：
# 输入: "sea", "eat"
# 输出: 2
# 解释: 第一步将"sea"变为"ea"，第二步将"eat"变为"ea"
class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        dp = [[0] * (len(word2)+1) for _ in range(len(word1)+1)]
        for i in range(len(word1)+1):
            dp[i][0] = i##===================================
        for j in range(len(word2)+1):
            dp[0][j] = j##===================================
        for i in range(1, len(word1)+1):
            for j in range(1, len(word2)+1):
                if word1[i-1] == word2[j-1]:
                    dp[i][j] = dp[i-1][j-1]##===================================
                else:
                    dp[i][j] = min(dp[i-1][j-1] + 2, dp[i-1][j] + 1, dp[i][j-1] + 1)##===================================##===================================
        return dp[-1][-1]
                # ####编辑距离
                # def edit(word1, word2):
                #     n1 = len(word1)
                #     n2 = len(word2)
                #     dp = [[0]*(n2+1) for i in range(n1+1)]
                #     for i in range(1, n1+1):
                #         dp[i][0] = dp[i-1][0]+1
                #     for j in range(1, n2+1):
                #         dp[0][j] = dp[0][j-1]+1
                #
                #     for i in range(n1+1):
                #         for j in range(n2+1):
                #             if word1[i-1] ==  word2[j-1]:
                #                 dp[i][j] = dp[i-1][j-1]
                #             else:
                #                 dp[i][j] = min(dp[i-1][j-1],    dp[i][j-1],    dp[i-1][j])+1
                #     return dp[-1][-1]
                # word1 = "ad"
                # word2 = "abc"
                # res = edit(word1, word2)
                # print(res)
#72. 编辑距离
# 动态规划：建立二维数组dp, dp[i][j]代表从word1前i个字符子串到word2前j个字符子串的编辑距离，则：
# 如果word1[i] == word2[j], dp[i][j] = dp[i-1][j-1]
# 如果不等，则dp[i][j] = min(dp[i-1][j-1], dp[i-1][j], dp[i][j-1]) + 1, 分别对应替换一个字符操作、删除一个字符、增加一个字符。
# 开头增加一行和一列空字符，作为初始化状态。
#
# 给你两个单词 word1 和 word2，请你计算出将 word1 转换成 word2 所使用的最少操作数 。
# 你可以对一个单词进行如下三种操作：
# 插入一个字符
# 删除一个字符
# 替换一个字符
# 示例 1：
# 输入：word1 = "horse", word2 = "ros"
# 输出：3
# 解释：
# horse -> rorse (将 'h' 替换为 'r')
# rorse -> rose (删除 'r')
# rose -> ros (删除 'e')
class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        dp = [[0] * (len(word2)+1) for _ in range(len(word1)+1)]
        for i in range(len(word1)+1):
            dp[i][0] = i##===================================
        for j in range(len(word2)+1):
            dp[0][j] = j##===================================
        for i in range(1, len(word1)+1):
            for j in range(1, len(word2)+1):
                if word1[i-1] == word2[j-1]:
                    dp[i][j] = dp[i-1][j-1]#不操作##===================================
                else:             #替换             #word1删       #word1增加==word2删
                    dp[i][j] = min(dp[i-1][j-1],    dp[i-1][j],    dp[i][j-1])    +1##===================================##===================================
                # if dp[i][j] == dp[i-1][j-1]: 替换 c += 1
                # if dp[i][j] == : c += 1
                # if dp[i][j] == : c += 1
        #这里有同学发现了，怎么都是删除元素，添加元素去哪了。
        #word2添加一个元素，相当于word1删除一个元素，
        #例如word1 = "ad" ，word2 = "a"，word1删除元素'd' 和 word2添加一个元素'd'，变成word1="a", word2="ad"，操作数一样！
        return dp[-1][-1]






# ### 编辑距离的计算
# 编辑距离可以用来计算两个字符串的相似度，它的应用场景很多，其中之一是拼写纠正（spell correction）。
# 编辑距离的定义是给定两个字符串str1和str2, 我们要计算通过最少多少代价cost可以把str1转换成str2.
# 举个例子：
# 输入:   str1 = "geek", str2 = "gesek"
# 输出:  1
# 插入 's'即可以把str1转换成str2
#
# 输入:   str1 = "cat", str2 = "cut"
# 输出:  1
# 用u去替换a即可以得到str2
#
# 输入:   str1 = "sunday", str2 = "saturday"
# 输出:  3
##===================================
##===================================
##===================================
##===================================
# 我们假定有三个不同的操作： 1. 插入新的字符   2. 替换字符   3. 删除一个字符。 每一个操作的代价为1.
# 基于动态规划的解法
def edit_dist(str1, str2):####dis = edit_dist("sunday", "saturday")dis = edit_dist("中国的首都是", "中国的首都在哪儿")
    # m，n分别字符串str1和str2的长度
    m = len(str1)####6
    n = len(str2)####8
    # 构建二位数组来存储子问题（sub-problem)的答案
    dp = [[0 for x in range(n + 1)] for x in range(m + 1)]####6+1-8+1
    # 利用动态规划算法，填充数组
    # 利用动态规划算法，填充数组
    # 利用动态规划算法，填充数组
    # 利用动态规划算法，填充数组
    for i in range(m + 1):####6+1
        for j in range(n + 1):####8+1
            if i == 0:# 假设第一个字符串为空，则转换的代价为j (j次的插入)
                dp[i][j] = j
            elif j == 0:# 同样的，假设第二个字符串为空，则转换的代价为i (i次的插入)
                dp[i][j] = i
            ##===================================
            ##===================================
            ##===================================
            ##===================================
            # 如果最后一个字符相等，就不会产生代价
            elif str1[i - 1] == str2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:# 如果最后一个字符不一样，则考虑多种可能性，并且选择其中最小的值
                dp[i][j] = 1 + min(dp[i][j - 1],  # Insert0
                                   dp[i - 1][j],  # Remove2
                                   dp[i - 1][j - 1],  # Replace1
                                   )
    print(dp)
    #[[0, 1, 2, 3, 4, 5, 6, 7, 8],
    # [1, 0, 1, 2, 3, 4, 5, 6, 7],
    # [2, 1, 0, 1, 2, 3, 4, 5, 6],
    # [3, 2, 1, 0, 1, 2, 3, 4, 5],
    # [4, 3, 2, 1, 0, 1, 2, 3, 4],
    # [5, 4, 3, 2, 1, 0, 1, 2, 3],
    # [6, 5, 4, 3, 2, 1, 1, 2, 3]]
    return dp[m][n]
## 输入:   str1 = "geek", str2 = "gesek"
## 输出:  1
## 插入 's'即可以把str1转换成str2
# dis = edit_dist("geek", "gesek")
# print(dis)####1
####
## 输入:   str1 = "sunday", str2 = "saturday"
## 输出:  3
# dis = edit_dist("sunday", "saturday")
# print(dis)####3
####
dis = edit_dist("中国的首都是", "中国的首都在哪儿")
print(dis)####3
##===================================
##===================================
##===================================
##===================================
from nltk.metrics import distance
print(distance.edit_distance('中国的首都是', '中国的首都在哪儿'))####3
print("##===================================")
# ### 生成指定编辑距离的单词
# 给定一个单词，我们也可以生成编辑距离为K的单词列表。 比如给定 str="apple"，K=1, 可以生成“appl”, "appla", "pple"...等
# 下面看怎么生成这些单词。 还是用英文的例子来说明。 仍然假设有三种操作 - 插入，删除，替换
def generate_edit_one(str):
    """
    给定一个字符串，生成编辑距离为1的字符串列表。
    """
    letters = 'abcdefghijklmnopqrstuvwxyz'
    splits = [(str[:i], str[i:])    for i in range(len(str) + 1)]####[('', 'apple'), ('a', 'pple'), ('ap', 'ple'), ('app', 'le'), ('appl', 'e'), ('apple', '')]
    inserts = [L + c + R    for L, R in splits    for c in letters]####156
    deletes = [L + R[1:]    for L, R in splits if R]####5==<class 'list'>: ['pple', 'aple', 'aple', 'appe', 'appl']
    replaces = [L + c + R[1:]   for L, R in splits if R    for c in letters]####130
    # return set(splits)
    return set(inserts + deletes + replaces)
# print(len(generate_edit_one("apple")))####281
# print(generate_edit_one("apple"))####{'tpple', 'applje', 'apzple', 'appe', 'apaple', 'rapple',

def generate_edit_two(str):
    """
    给定一个字符串，生成编辑距离不大于2的字符串
    """
    return [e2   for e1 in generate_edit_one(str)   for e2 in generate_edit_one(e1)]
# print (len(generate_edit_two("apple")))####86524
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
def 子数组_子串xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
print("##===================================##===================================")
# 53最大子数组和（连续）
#给你一个整数数组 nums ，请你找出一个具有最大和的连续子数组（子数组最少包含一个元素），返回其最大和。
# 子数组 是数组中的一个连续部分。
class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        dp = [0] * len(nums)#[0  for _ in range(len(nums))]
        dp[0] = nums[0]
        result = dp[0]
        for i in range(1, len(nums)):
            dp[i] = max(dp[i-1]+nums[i], nums[i])####max##===================================
            result = max(result, dp[i])
        print(dp)
        return max(dp) #result
####动态数组优化
####动态数组优化
                # def maxsum(nums):
                #     MaxSum = nums[0]
                #     sum = 0
                #     for i in range(len(nums)):
                #         sum += nums[i]
                #         if sum > MaxSum:
                #             MaxSum = sum
                #         if sum < 0:
                #             sum = 0
                #     return MaxSum
# class Solution:
#     def maxSubArray(self, nums: List[int]) -> int:
#         if len(nums) == 0:
#             return 0
#         tem_sum = 0
#         res = nums[0]
#         for num in nums:
#             tem_sum = max(tem_sum+num, num)####max##===================================
#             res = max(res, tem_sum)
#         return res
print(Solution().maxSubArray([-2, 1, -2, 4, -1, 2, 1, -5, 4]))
print("##===================================##===================================")
#152. 乘积最大子数组（连续）
# 给你一个整数数组 nums ，请你找出数组中乘积最大的连续子数组（该子数组中至少包含一个数字），并返回该子数组所对应的乘积。
# 示例 1:
# 输入: [2,3,-2,4]
# 输出: 6
# 解释: 子数组 [2,3] 有最大乘积 6。
####两个正数、两个负数相乘都会得到正数。所以求解的时候需要考虑负数的情况
####若想要最终的乘积最大，则应该使子数组中的正数元素尽可能的大，负数元素尽可能的小。所以可以维护一个最大值变量和最小值变量。
class Solution:####乘积最大子数组（连续）
    def maxProduct(self, nums: List[int]) -> int:
        size = len(nums)####4
        dp_max = [0  for _ in range(size)]
        dp_min = [0  for _ in range(size)]
        dp_max[0] = nums[0]
        dp_min[0] = nums[0]
        ####
        for i in range(1, size):####4
            dp_max[i] = max(dp_max[i-1]*nums[i],    nums[i],    dp_min[i-1]*nums[i])
            dp_min[i] = min(dp_max[i-1]*nums[i],    nums[i],    dp_min[i-1]*nums[i])
        # print(dp_max)####[2, 6, -2, 4]
        # print(dp_min)####[2, 3, -12, -48]
        return max(dp_max)
print(Solution().maxProduct([2,3,-2,4]))
####动态数组优化
####动态数组优化
class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        size = len(nums)
        max_num, min_num = nums[0], nums[0]
        ####
        ans = nums[0]
        for i in range(1, size):####4
            temp_max = max_num
            temp_min = min_num
            max_num = max(temp_max * nums[i],    nums[i],    temp_min * nums[i])
            min_num = min(temp_min * nums[i],    nums[i],    temp_max * nums[i])
            ans = max(max_num, ans)
        return ans
# ####
# #当然，因为状态转移方程中只涉及到当前元素和前一个元素，所以我们也可以不使用数组，只使用两个变量来维护 dp_{max}[i]dp max[i] 和 dp_{min}[i]dp min[i]。可参考「2. 解法二」的代码。
# print("##====全为非负数时")
# class Solution:####乘积最大子数组（连续）
#     def maxProduct(self, nums: List[int]) -> int:
#         size = len(nums)####4
#         dp_max = [0  for _ in range(size)]
#         dp_max[0] = nums[0]
#         ####
#         for i in range(1, size):####4
#             dp_max[i] = max(dp_max[i-1]*nums[i],    nums[i])
#         print(dp_max)####[2, 0, 3, 3, 0, 4, 20]
#         return max(dp_max)
# print(Solution().maxProduct([2,0,3,1,0,4,5]))####20
print("##===================================##===================================")
#674. 最长连续递增序列
# #给定一个未经排序的整数数组，找到最长且 连续递增的子序列，并返回该序列的长度。
# 连续递增的子序列 可以由两个下标 l 和 r（l < r）确定，如果对于每个 l <= i < r，都有 nums[i] < nums[i + 1] ，
# 那么子序列 [nums[l], nums[l + 1], ..., nums[r - 1], nums[r]] 就是连续递增子序列。
class Solution:
    def findLengthOfLCIS(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        result = 1
        dp = [1] * len(nums)
        for i in range(1, len(nums)):
            if nums[i] > nums[i-1]:
                dp[i] = dp[i-1] + 1##===================================
            result = max(result, dp[i])
        print(dp)
        return result #max(dp)
                # class Solution:
                #     def findLengthOfLCIS(self, nums: List[int]) -> int:
                #         if len(nums) == 0:
                #             return 0
                #         result = 1
                #         dp = [1] * len(nums)
                #         for i in range(len(nums) - 1):
                #             if nums[i + 1] > nums[i]:
                #                 dp[i + 1] = dp[i] + 1
                #             result = max(result, dp[i + 1])
                #         print(dp)
                #         return result #max(dp)
                # class Solution:
                #     def findLengthOfLCIS(self, nums: List[int]) -> int:
                #         if not nums:
                #             return 0
                #         max_length = 1
                #         current_length = 1
                #         for i in range(1, len(nums)):
                #             if nums[i] > nums[i - 1]:
                #                 current_length += 1
                #                 max_length = max(max_length, current_length)
                #             else:
                #                 current_length = 1
                #         return max_length
                # #贪心法
                # class Solution:
                #     def findLengthOfLCIS(self, nums: List[int]) -> int:
                #         if len(nums) == 0:
                #             return 0
                #         result = 1 #连续子序列最少也是1
                #         count = 1
                #         for i in range(len(nums)-1):
                #             if nums[i+1] > nums[i]: #连续记录
                #                 count += 1
                #             else: #不连续，count从头开始
                #                 count = 1
                #             result = max(result, count)
                #         return result

#581. 最短无序连续子数组
# 找出一个连续子数组，如果对子数组进行升序排序，那么整个数组都会变为升序排序。
# 请你找出符合题意的 最短 子数组，并输出它的长度。
# 输入：nums = [2,6,4,8,10,9,15]输出：5
# 解释：你只需要对 [6, 4, 8, 10, 9] 进行升序排序，那么整个表都会变为升序排序。
# 输入：nums = [1,2,3,4]输出：0
class Solution:
    def findUnsortedSubarray(self, nums: List[int]) -> int:
        sort_nums = sorted(nums)
        unmatch_index = []
        for i in range(len(nums)):
            if nums[i] != sort_nums[i]:
                unmatch_index.append(i)
        if not unmatch_index:
            return 0
        return unmatch_index[-1] - unmatch_index[0] + 1

长度最小的子数组
print("##===================================##===================================")
print("##===================================##===================================")
print("##===================================##===================================")
print("##===================================##===================================")
print("##===================================##===================================")
print("##===================================##===================================")
print("##===================================##===================================")
print("##===================================##===================================")
#
#718. 最长重复子数组
# 给两个整数数组 A 和 B ，返回两个数组中公共的、长度最长的子数组的长度。
# 示例：
# 输入：
# A: [1,2,3,2,1]
# B: [3,2,1,4,7]
# 输出：3  #长度最长的公共子数组是 [3, 2, 1] 。
class Solution:
    def findLength(self, A: List[int], B: List[int]) -> int:
        dp = [[0] * (len(B)+1) for _ in range(len(A)+1)]
        result = 0##===================================
        for i in range(1, len(A)+1):
            for j in range(1, len(B)+1):
                if A[i-1] == B[j-1]:
                    dp[i][j] = dp[i-1][j-1] + 1
                result = max(result, dp[i][j])##===================================
        return result
####动态数组优化
####动态数组优化
class Solution:
    def findLength(self, A: List[int], B: List[int]) -> int:
        dp = [0] * (len(B) + 1)
        result = 0
        for i in range(1, len(A)+1):
            for j in range(len(B), 0, -1):
                if A[i-1] == B[j-1]:
                    dp[j] = dp[j-1] + 1
                else:
                    dp[j] = 0 #注意这里不相等的时候要有赋0的操作
                result = max(result, dp[j])
        return result
print("##========")
print("##========")
print("##========")
print("##========")
#718. 最长公共子串：两个字符串中连续相等的最长子串(必须子串连续)
def LCstring(A,B):####print(LCS("helloworld","loop"))#10  #4
    dp = [[0 for i in range(len(B)+1)] for j in range(len(A)+1)]####4+1-10+1
    result = 0##===================================
    index = 0
    for i in range(1,len(A)+1):####loop####4+1
        for j in range(1,len(B)+1):####helloworld####10+1
            if  A[i-1] == B[j-1]:
                dp[i][j] = dp[i-1][j-1]+1
                if result < dp[i][j]:##===================================
                    index = i##===================================
                result = max(result,dp[i][j])
    string = A[index-result:index]##===================================
    print(result)#2
    print(index)#5
    return dp,result,    string##===================================
print(LCstring("helloworld","loop"))
#([[0, 0, 0, 0, 0],
# [0, 0, 0, 0, 0],
# [0, 0, 0, 0, 0],
# [0, 1, 0, 0, 0],
# [0, 1, 0, 0, 0],
# [0, 0, 2, 1, 0],
# [0, 0, 0, 0, 0],
# [0, 0, 1, 1, 0],
# [0, 0, 0, 0, 0],
#  [0, 1, 0, 0, 0],
# [0, 0, 0, 0, 0]], 2, 'lo')
                # ([[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
                #   [0, 0, 0, 1, 1, 0, 0, 0, 0, 1, 0],
                #   [0, 0, 0, 0, 0, 2, 0, 1, 0, 0, 0],
                #   [0, 0, 0, 0, 0, 1, 0, 1, 0, 0, 0],
                #   [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]], ====2, ===='lo')
                # print(LCstring("hellooxworld", "looxoxp"))
                # ([[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0], [0, 0, 0, 1, 1, 0, 0, 0, 0, 0, 0, 1, 0],
                #   [0, 0, 0, 0, 0, 2, 1, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 1, 3, 0, 0, 1, 0, 0, 0],
                #   [0, 0, 0, 0, 0, 0, 0, 4, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 1, 1, 0, 0, 1, 0, 0, 0],
                #   [0, 0, 0, 0, 0, 0, 0, 2, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]],
                #  4, 'loox')
                ####
                # class LongestSubstring:
                #     def findLongest(self, A, n, B, m):
                #         dp = [[0 for i in range(n)] for j in range(m)]
                #         max_ = 0
                #         for i in range(m):
                #             for j in range(n):
                #                 if B[i] == A[j]:
                #                     if i>0 and j >0:
                #                         dp[i][j]=dp[i-1][j-1] +1
                #                     else:
                #                         dp[i][j] = 1
                #                     if dp[i][j]>max_:
                #                         max_=dp[i][j]
                #         return max_

####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
def 回文xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
def 回文xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
def 回文xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
def 回文xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
def 回文_整数xxxxxxxx__9回文数__906超级回文数______():
    pass
# 9回文数##===================================
# 给你一个整数x，如果是回文整数返回true；否则返回 false 。
class Solution:
    def isPalindrome(self, x: int) -> bool:
        #方法1：将整数转换成字符串，然后反转，比较是否相等
        # x = str(x)
        # if x == x[::-1]:
        #     return True
        # else:
        #     return False
        #方法2：每次将整数的最后一位放到新数的最后一位
        if x < 0:
            return False
        res, y = 0, x
        while y != 0:
            res = res*10 +y%10
            y //=10
        return res == x
# 906超级回文数 ##===================================
# 如果一个正整数自身是回文数，而且它也是一个回文数的平方，那么我们称这个数为超级回文数。
# 现在，给定两个正整数 L 和 R （以字符串形式表示），返回包含在范围 [L, R] 中的超级回文数的数目。
class Solution(object):
    def superpalindromesInRange(self, L, R):##========https://leetcode.cn/problems/super-palindromes/solutions/2589735/yu-chu-li-hui-wen-shu-mo-ban-ti-xing-zon-j7io/
        L, R = int(L), int(R)
        MAGIC = 100000
        def reverse(x):
            ans = 0
            while x:
                ans = 10 * ans + x % 10
                x //= 10
            return ans
        def is_palindrome(x):
            return x == reverse(x)
        ####
        ans = 0
        # count odd length
        for k in range(MAGIC):
            s = str(k)  # Eg. s = '1234'
            t = s + s[-2::-1]  # t = '1234321'
            v = int(t) ** 2
            if v > R: break
            if v >= L and is_palindrome(v):
                ans += 1
        # count even length
        for k in range(MAGIC):
            s = str(k)  # Eg. s = '1234'
            t = s + s[::-1]  # t = '12344321'
            v = int(t) ** 2
            if v > R: break
            if v >= L and is_palindrome(v):
                ans += 1
        return ans


866回文素数=回文质数
求出大于或等于 N 的最小回文素数。
如果一个数大于1，且其因数只有1和它自身，那么这个数是素数。
例如，2，3，5，7，11 以及 13 是素数。
如果一个数从左往右读与从右往左读是一样的，那么这个数是回文数。
例如，12321 是回文数。
输入：6输出：7
输入：8输出：11
输入：13输出：101
class Solution(object):
    def primePalindrome(self, N):
        def is_prime(n: int) -> bool:####=====2614对角线上的质数
            i = 2
            while i * i <= n:
                if n % i == 0:
                    return False
                i += 1
            return n >= 2  # 1 不是质数
        def is_prime(n):
            return n > 1 and all(n % d for d in xrange(2, int(n**.5) + 1))
        def reverse(x):
            ans = 0
            while x:
                ans = 10 * ans + x % 10
                x /= 10
            return ans
        while True:
            if N == reverse(N) and is_prime(N):
                return N
            N += 1
            if 10**7 < N < 10**8:
                N = 10**8

479最大回文数乘积
给定一个整数n ，返回可表示为两个n位整数乘积的 最大回文整数。
因为答案可能非常大，所以返回它对 1337 取余 。
输入：n = 2输出：987解释：99 x 91 = 9009, 9009 % 1337 = 987
输入： n = 1输出： 9
class Solution:
    def largestPalindrome(self, n: int) -> int:
        if n == 1:
            return 9
        upper = 10 ** n - 1
        for left in range(upper, upper // 10, -1):  # 枚举回文数的左半部分
            p, x = left, left
            while x:
                p = p * 10 + x % 10  # 翻转左半部分到其自身末尾，构造回文数 p
                x //= 10
            x = upper
            while x * x >= p:
                if p % x == 0:  # x 是 p 的因子
                    return p % 1337
                x -= 1


564寻找最近的回文数
整数的字符串n，返回与它最近的回文整数（不包括自身）。如果不止一个，返回较小的那个。
“最近的”定义为两个整数差的绝对值最小。
输入: n = "123"输出: "121"
输入: n = "1"输出: "0"
解释: 0 和 2是最近的回文，但我们返回最小的，也就是 0。
        class Solution:
            def nearestPalindromic(self, n: str) -> str:
                length, int_n = len(n), int(n)
                if int_n < 10 or int_n == 10 ** (length-1): return str(int_n-1)
                if int_n - 1 == 10 ** (length-1): return str(int_n-2)
                if int_n + 1 == 10 ** length: return str(int_n + 2)

                pre = int(n[:(length+1)//2])
                tmp = [s[:length//2] + s[::-1] for s in [str(pre + dx) for dx in (-1, 0, 1)]]
                return min(tmp, key=lambda x: (x==n, abs(int(x)-int_n)))
class Solution:##========https://leetcode.cn/problems/super-palindromes/solutions/2589735/yu-chu-li-hui-wen-shu-mo-ban-ti-xing-zon-j7io/
    def nearestPalindromic(self, n: str) -> str:
        m = len(n)
        candidates = [10 ** (m - 1) - 1, 10 ** m + 1]
        # 为防止位数变化导致构造的回文整数错误，因此直接构造999，1000001等作为备选答案
        selfPrefix = int(n[:(m + 1) // 2])
        # 用原数的前半部分，前半部分+1后，前半部分-1后，替换后半部分得到的回文整数。
        for x in range(selfPrefix - 1, selfPrefix + 2):
            y = x if m % 2 == 0 else x // 10
            while y:
                x = x * 10 + y % 10
                y //= 10
            candidates.append(x)
        ans = -1
        selfNumber = int(n)
        for candidate in candidates:
            if candidate != selfNumber:
                if ans == -1 or \
                        abs(candidate - selfNumber) < abs(ans - selfNumber) or \
                        abs(candidate - selfNumber) == abs(ans - selfNumber) and candidate < ans:
                    ans = candidate
        return str(ans)
#
2967. 使数组成为等数数组的最小代价
给你一个长度为 n 下标从 0 开始的整数数组 nums 。
你可以对 nums 执行特殊操作 任意次 （也可以 0 次）。每一次特殊操作中，你需要 按顺序 执行以下步骤：
从范围 [0, n - 1] 里选择一个下标 i 和一个 正 整数 x 。
将 |nums[i] - x| 添加到总代价里。
将 nums[i] 变为 x 。
如果一个正整数正着读和反着读都相同，那么我们称这个数是 回文数 。比方说，121 ，2552 和 65756 都是回文数，但是 24 ，46 ，235 都不是回文数。
如果一个数组中的所有元素都等于一个整数 y ，且 y 是一个小于 109 的 回文数 ，那么我们称这个数组是一个 等数数组 。
请你返回一个整数，表示执行任意次特殊操作后使 nums 成为 等数数组 的 最小 总代价。
# 严格从小到大生成回文数
import bisect##========https://leetcode.cn/problems/super-palindromes/solutions/2589735/yu-chu-li-hui-wen-shu-mo-ban-ti-xing-zon-j7io/
res = []
base = 1
while base <= 10000:
    for i in range(base, base * 10):
        # 生成奇数长度的回文数
        x = i
        t = i // 10
        while t:
            x = x * 10 + t % 10
            t //= 10
        res.append(x)
    if base <= 1000:
        for i in range(base, base * 10):
            # 生成偶数的
            x = i
            t = i
            while t:
                x = x * 10 + t % 10
                t //= 10
            res.append(x)
    base *= 10
res.append(1000000001)  # 哨兵，防止下面代码中的 i 下标越界
class Solution:
    def minimumCost(self, nums: List[int]) -> int:
        nums.sort()
        def cost(i):
            target = res[i]
            return sum(abs(x - target) for x in nums)
        n = len(nums)
        i = bisect.bisect_left(res, nums[(n - 1) // 2])
        if res[i] <= nums[n // 2]:
            return cost(i)
        return min(cost(i - 1), cost(i))


面试题01_04回文排列##===================================##===================================
class Solution:
    def canPermutePalindrome(self, s: str) -> bool:
        # 初始化哈希表
        dic = defaultdict(int)
        # 统计字符串中各字符的数量
        for c in s:
            dic[c] += 1
        odd = 0
        for val in dic.values():
            # 统计“数量为奇数”字符的个数
            if val % 2 == 1:
                odd += 1
                # 若“数量为奇数”的字符个数 > 1 ，则不是回文串排列
                if odd > 1:
                    return False
        # 若“数量为奇数”的字符个数 <= 1 ，则是回文串排列
        return True


####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
#
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
def 回文_串xxxxxxxx():
    pass
# 剑指 Offer II 018. 有效的回文  ##===================================
# 给定一个字符串 s ，验证 s 是否是 回文串 ，只考虑字母和数字字符，可以忽略字母的大小写。
# 本题中，将空字符串定义为有效的 回文串 。
# # 输入s = "A man, a plan, a canal: Panama"# 输出: true# 解释"amanaplanacanalpanama" 是回文串
#
# 125. 验证回文串
# 给定一个字符串，验证它是否是回文串，只考虑字母和数字字符，可以忽略字母的大小写。
# 说明：本题中，我们将空字符串定义为有效的回文串。
#输入: "A man, a plan, a canal: Panama"输出: true解释："amanaplanacanalpanama" 是回文串
# 输入: "race a car"输出: false解释："raceacar" 不是回文串
class Solution:#----双指针法----
    def isPalindrome(self, s: str) -> bool:
        # s = [ch.lower() for ch in s if ch.isalnum()]
        s = [ch.lower() for ch in s if (ch.isalpha() or ch.isdigit())]
        l,r = 0,len(s)-1 # 初始化双指针
        while l < r: # 有效条件
            if s[l] != s[r]:
                return False # 双指针判断
            l,r = l+1,r-1 # 更新双指针
        return True
#剑指 Offer II 019. 最多删除一个字符得到回文##===================================
#注意：本题与主站 680 题相同： https://leetcode-cn.com/problems/valid-palindrome-ii/
#
# 680. 验证回文字符串 Ⅱ----最多删除一个字符得到回文
# 非空字符串s，最多删除一个字符。判断是否能成为回文字符串。
# 输入: s = "abca"输出: true解释: 你可以删除c字符。
#输入: s = "abc"输出: false
class Solution:
    def validPalindrome(self, s: str) -> bool:
        def checkPalindrome(low, high):
            i, j = low, high
            while i < j:
                if s[i] != s[j]:
                    return False
                i += 1
                j -= 1
            return True
        #
        low, high = 0, len(s) - 1
        while low < high:
            if s[low] == s[high]:
                low += 1
                high -= 1
            else:
                return checkPalindrome(low+1, high) \
                        or checkPalindrome(low, high - 1)
        return True


#336. 回文对
# 一组互不相同的单词，找出所有不同的索引对(i,j)，使得words[i]+words[j]可拼接成回文串。
# 输入：words = ["abcd","dcba","lls","s","sssll"]输出：[[0,1],[1,0],[3,2],[2,4]]
# 解释：可拼接成的回文串为 ["dcbaabcd","abcddcba","slls","llssssll"]
# 输入：words = ["bat","tab","cat"]输出：[[0,1],[1,0]]
# 解释：可拼接成的回文串为 ["battab","tabbat"]
# 输入：words = ["a",""] 输出：[[0,1],[1,0]]
class Solution:#https://leetcode.cn/problems/palindrome-pairs/solution/336-hui-wen-dui-chao-xiang-xi-qian-zhui-yu-hou-zhu/
    def palindromePairs(self, words: List[str]) -> List[List[int]]:
        #----暴力解法
        # 最后运行时间超时了，看评论js和c可以通过暴力求解
        n = len(words)
        ans = list()
        for i in range(n):
            for j in range(n):
                if j != i:
                    tmp =  words[i] + words[j]
                    if tmp == tmp[::-1]:
                        ans.append([i, j])
        return ans
class Solution:#后续想到了前缀与后缀的解法，效率挺高的
    def palindromePairs(self, words: List[str]) -> List[List[int]]:
        #----枚举前缀和后缀
        # 如果两个字符串k1，k2组成一个回文字符串会出现三种情况
        # len(k1) == len(k2),则需要比较k1 == k2[::-1]
        # len(k1) < len(k2),例如，k1=a, k2=abb,可组成abba
        #   因为k2后缀bb已经是回文字符串了，则需要找k1与k2剩下相等的部分
        # len(k1) > len(k2),例如，k1=bba, k2=a,组成abba
        #   因为k1前缀bb已经是回文字符串了，则需要找k1剩下与k2相等的部分
        res = []
        worddict = {word: i for i, word in enumerate(words)}  # 构建一个字典，key为word，valie为索引
        for i, word in enumerate(words):#i为word索引，word为字符串
            for j in range(len(word)+1):#这里+1是因为，列表切片是前闭后开区间
                tmp1 = word[:j]  # 字符串的前缀
                tmp2 = word[j:]  # 字符串的后缀
                if tmp1[::-1] in worddict and worddict[tmp1[::-1]] != i and tmp2 == tmp2[::-1]:
                    # 当word的前缀在字典中，且不是word自身，且word剩下部分是回文(空也是回文)
                    # 则说明存在能与word组成回文的字符串
                    res.append([i, worddict[tmp1[::-1]]])  # 返回此时的word下标和找到的字符串下标
                #
                if j > 0 and tmp2[::-1] in worddict and worddict[tmp2[::-1]] != i and tmp1 == tmp1[::-1]:
                    # 当word的后缀在字典中，且不是word自身，且word剩下部分是回文(空也是回文)
                    # 则说明存在能与word组成回文的字符串
                    # 注意：因为是后缀，所以至少要从word的第二位算起，所以j>0
                    res.append([worddict[tmp2[::-1]], i])  # 返回此时的word下标和找到的字符串下标
        return res

#1177. 构建回文串检测#----下面的超时----位运算加速----
# 输入：s = "abcda", queries = [[3,3,0],[1,2,0],[0,3,1],[0,3,2],[0,4,1]]
# 输出：[true,false,false,true,true]
# queries[0] : 子串 = "d"，回文。
# queries[1] : 子串 = "bc"，不是回文。
# queries[2] : 子串 = "abcd"，只替换 1 个字符是变不成回文串的。
# queries[3] : 子串 = "abcd"，可以变成回文的 "abba"。 也可以变成 "baab"，先重新排序变成 "bacd"，然后把 "cd" 替换为 "ab"。
# queries[4] : 子串 = "abcda"，可以变成回文的 "abcba"。
# class Solution:
#     def canMakePaliQueries(self, s: str, queries: List[List[int]]) -> List[bool]:
#         ans = [True] * len(queries)
#         for i, (l, r, k) in enumerate(queries):
#             if k < 13:
#                 d = collections.Counter(s[l: r + 1])
#                 t = len([0 for ct in d.values() if ct % 2])
#                 ans[i] = t <= 2 * k + (r + 1 - l) % 2
#         return ans
#
from collections import Counter
from typing import List
class Solution:
    def canMakePaliQueries(self, s: str, queries: List[List[int]]) -> List[bool]:
        def palindromic(s, n):
            return n >= sum(v % 2 == 1 for v in Counter(s).values()) // 2
        return [palindromic(s[left:right+1], n) for left, right, n in queries]




####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
#
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
#
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
#
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
def 回文____子序列xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
# 1332. 删除回文子序列
# 给你一个字符串 s，它仅由字母 'a' 和 'b' 组成。每一次删除操作都可以从 s 中删除一个回文 子序列。
# 返回删除给定字符串中所有字符（字符串为空）的最小删除次数。
# 「子序列」定义：如果一个字符串可以通过删除原字符串某些字符而不改变原字符顺序得到，那么这个字符串就是原字符串的一个子序列。
# 「回文」定义：如果一个字符串向后和向前读是一致的，那么这个字符串就是一个回文。
class Solution:
    def removePalindromeSub(self, s: str) -> int:
        return 1 if s == s[::-1] else 2


# 730. 统计不同回文子序列
# 给定一个字符串 s，返回 s 中不同的非空「回文子序列」个数 。
# 通过从 s 中删除 0 个或多个字符来获得子序列。
# 注意： 结果可能很大，你需要对 109 + 7 取模 。
# 输入：s = 'bccb'解释：6 个不同的非空回文子字符序列分别为：'b', 'c', 'bb', 'cc', 'bcb', 'bccb'。
# 注意：'bcb' 虽然出现两次但仅计数一次。
# 输入：s = 'abcdabcdabcdabcdabcdabcdabcdabcddcbadcbadcbadcbadcbadcbadcbadcba'
# 输出：104860361解释：共有 3104860382 个不同的非空回文子序列，104860361 对 109 + 7 取模后的值。
class Solution:
    def countPalindromicSubsequences(self, S: str) -> int:
        n = len(S)
        # M = 1e9 +7
        dp = [[0] * n for _ in range(n)]
        for i in range(n):
            dp[i][i] = 1
        for size in range(2, n + 1):
            for i in range(n - size + 1):  # n-size +1  逆序遍历
                j = i + size - 1
                if S[i] != S[j]:
                    dp[i][j] = dp[i + 1][j] + dp[i][j - 1] - dp[i + 1][j - 1]
                else:
                    dp[i][j] = dp[i + 1][j - 1] * 2  # 小区间一分 外面套的大区间又有一份 所以*2
                    l, r = i + 1, j - 1
                    while l <= r and S[l] != S[i]: l += 1
                    while l <= r and S[r] != S[i]: r -= 1
                    if l > r:
                        dp[i][j] += 2
                    elif l == r:
                        dp[i][j] += 1
                    else:
                        dp[i][j] -= dp[l + 1][r - 1]
                dp[i][j] %= 1000000007
        return dp[0][-1]




#516. 最长回文子序列====子序列仅仅返回长度
# 给你一个字符串 s ，找出其中最长的回文子序列，并返回该序列的长度。
# 子序列定义为：不改变剩余字符顺序的情况下，删除某些字符或者不删除任何字符形成的一个序列。
# 示例 1：
# 输入：s = "bbbab"
# 输出：4
# 解释：一个可能的最长回文子序列为 "bbbb" 。
# 示例 2：
# 输入：s = "cbbd"
# 输出：2
# 解释：一个可能的最长回文子序列为 "bb" 。
class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        dp = [[0] * len(s) for _ in range(len(s))]
        for i in range(len(s)):
            dp[i][i] = 1
        for i in range(len(s)-1, -1, -1):#注意遍历顺序##===================================
            for j in range(i+1, len(s)):##===================================
                if s[i] == s[j]:
                    dp[i][j] = dp[i+1][j-1] + 2##===================================
                else:
                    dp[i][j] = max(dp[i+1][j], dp[i][j-1])##===================================
        return dp[0][-1]




#1312. 让字符串成为回文串的最少插入次数----困难----
# s，每一次操作你都可以在字符串的任意位置插入任意字符。
# 请你返回让 s 成为回文串的 最少操作次数 。
# 输入：s = "zzazz"输出：0
# 解释：字符串 "zzazz" 已经是回文串了，所以不需要做任何插入操作。
# 输入：s = "mbadm"输出：2
# 解释：字符串可变为 "mbdadbm" 或者 "mdbabdm" 。
# 输入：s = "leetcode"输出：5
# 解释：插入 5 个字符后字符串变为 "leetcodocteel" 。
#
####https://leetcode.cn/problems/minimum-insertion-steps-to-make-a-string-palindrome/solution/1312-by-jiatelin-tcio/
class Solution:
    def minInsertions(self, s: str) -> int:
        # dp = [[0 for _ in range(len(s))] for _ in range(len(s))]
        dp = [[0] * len(s) for _ in range(len(s))]
        for i in range(len(s)):
            dp[i][i] = 1
        # dp[i][j]表示s[i...j]内的最长子序列
        # dp[i][j]  =dp[i+1][j-1]+2 if s[i]===s[j]
                     #else max(dp[i+1][j], dp[i][j-1])
        for i in range(len(s)-2, -1, -1):
            for j in range(i+1, len(s)):#我们只处理n*n数组的右上角矩阵
                if s[i] == s[j]:
                    if j-i>=2:
                        dp[i][j] = dp[i+1][j-1] + 2
                    else:
                        dp[i][j] = 2
                else:
                    dp[i][j] = max(dp[i+1][j], dp[i][j-1])
        return len(s) -dp[0][-1]
#
#
# class Solution:#----dp官方----O(N 2)----O(N 2)----
#     def minInsertions(self, s: str) -> int:
#         n = len(s)
#         t = s[::-1]
#         dp = [[0] * (n+1) for _ in range(n+1)]
#         for i in range(1, n + 1):
#             for j in range(1, n + 1):
#                 dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
#                 if s[i - 1] == t[j - 1]:
#                     dp[i][j] = max(dp[i][j], dp[i - 1][j - 1] + 1)
#         return n - dp[n][n]
# class Solution:#----dp官方----O(N 2)----O(N 2)----
#     def minInsertions(self, s: str) -> int:
#         n = len(s)
#         dp = [[0] * n for _ in range(n)]
#         for span in range(2, n + 1):
#             for i in range(n - span + 1):
#                 j = i + span - 1
#                 dp[i][j] = min(dp[i + 1][j], dp[i][j - 1]) + 1
#                 if s[i] == s[j]:
#                     dp[i][j] = min(dp[i][j], dp[i + 1][j - 1])
#         return dp[0][n - 1]




####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
#
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
def 回文____分割回文串--个数--max--min--xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
# 剑指 Offer II 086. 分割回文子字符串
# 注意：本题与主站 131 题相同： https://leetcode-cn.com/problems/palindrome-partitioning/
#
#
# 131. 分割回文串----回溯方法##===================================
# 给定一个字符串 s ，请将 s 分割成一些子串，使每个子串都是 回文串 ，返回 s 所有可能的分割方案。
# 回文串 是正着读和反着读都一样的字符串。
#输入：s = "aab"
# 输出：[["a","a","b"],["aa","b"]]
# 输入：s = "a"
# 输出：[["a"]]
########回溯方法
########回溯方法
class Solution:
    # 双指针法判断是否是回文串
    def isPalindrome(s):
        n = len(s)
        i, j = 0, n - 1
        while i < j:
            if s[i] != s[j]:
                return False
            i += 1
            j -= 1
        return True
    def partition(self, s: str) -> List[List[str]]:
        res = []
        path = []  #放已经回文的子串
        def backtrack(s,startIndex):
            if startIndex == len(s):#如果起始位置已经大于s的大小，说明已经找到了一组分割方案了##===================================##===================================##===================================##===================================
                return res.append(path[:])
            #
            #
            for i in range(startIndex,len(s)):
                p = s[startIndex:i+1]#获取[startIndex,i+1]在s中的子串#--------ab##===================================
                if p == p[::-1]:#或者isPalindrome(p)##===================================
                    path.append(p)#是回文子串
                else:
                    continue  #不是回文，跳过
                backtrack(s,i+1)#寻找i+1为起始位置的子串##===================================
                path.pop()  #回溯过程，弹出本次已经填在path的子串
        backtrack(s,0)
        return res
####===================================================================================================================================
#最大回文分割----问题不合理----为len(s)
class Solution:####最大回文分割
    def maxCut(self, s: str) -> int:
        pass
#1147. 段式回文
# text。你应该把它分成k个子字符串 (subtext1, subtext2，…， subtextk)
# 要求满足:subtexti是非空字符串
# 所有子字符串连接等于text(即subtext1 + subtext2 + ... + subtextk==text)
# subtexti == subtextk-i+1 表示所有i的有效值(即1 <= i <= k )
# 返回k可能最大值。
# 输入：text = "ghiabcdefhelloadamhelloabcdefghi"输出：7
# 解释：拆分成 "(ghi)(abcdef)(hello)(adam)(hello)(abcdef)(ghi)"
# 输入：text = "merchant"输出：1
# 解释：我们可以把字符串拆分成 "(merchant)"。
# 输入：text = "antaprezatepzapreanta"输出：11
# 解释：拆分成 "(a)(nt)(a)(pre)(za)(tpe)(za)(pre)(a)(nt)(a)"
class Solution:
    def longestDecomposition(self, text: str) -> int:
        # not local tt
        resultresult = []
        n = len(text)#32
        res = 0
        L0, L = 0, 0#当前这段[L0,L]
        R = n - 1#31
        while L <= R:
            while text[L] != text[R]:
                L += 1#2====#8
            #
            if L == R:#相遇了
                res += 1
                return res
            elif L < R:#2--#31====#8--#28
                word_len = L - L0 + 1#当前这段的长度#3--#6
                if text[L0 : L+1] == text[R - word_len + 1 : R+1]:
                    resultresult.append(text[L0 : L+1])
                    resultresult.append(text[R - word_len + 1 : R+1])
                    print(resultresult)
                    res += 2#2==#4
                    L += 1#3==#9##===================================
                    L0 = L#3==#9##===================================
                    R -= word_len#28==#22##===================================
                else:
                    L += 1
            elif L > R:
                break
        return res
haystack =  "ghiabcdefhelloadamhelloabcdefghi"
print(Solution().longestDecomposition(haystack))#7
####===================================================================================================================================
# 剑指OfferII094最少回文分割
# 请将s分割成一些子串，使每个子串都是回文串，返回最少分割次数。
#
# 132. 分割回文串 II----最少分割次数
# 给你一个字符串 s，请你将 s 分割成一些子串，使每个子串都是回文。
# 返回符合要求的 最少分割次数 。
# 示例 1：
# 输入：s = "aab" 输出：1 解释：只需一次分割就可将 s 分割成 ["aa","b"] 这样两个回文子串。
# 示例 2： 输入：s = "a" 输出：0
# 示例 3： 输入：s = "ab" 输出：1
class Solution:
    def minCut(self, s: str) -> int:
        isPalindromic=[[False]*len(s) for _ in range(len(s))]
        for i in range(len(s)-1, -1,-1):
            for j in range(i, len(s)):
                if s[i]!=s[j]:
                    isPalindromic[i][j] = False
                elif  j-i<=1 or isPalindromic[i+1][j-1]:
                    isPalindromic[i][j] = True
        # print(isPalindromic)
        #
        #
        dp=[len(s)]*len(s)####dp=[sys.maxsize]*len(s)
        dp[0]=0
        for i in range(1, len(s)):
            if isPalindromic[0][i]:
                dp[i]=0
                continue
            for j in range(0,i):
                if isPalindromic[j+1][i]==True:
                    dp[i]=min(dp[i], dp[j]+1)
        return dp[-1]
# 1278. 分割回文串 III----
# 给你一个由小写字母组成的字符串 s，和一个整数 k。
# 请你按下面的要求分割字符串：
# 首先，你可以将 s 中的部分字符修改为其他的小写英文字母。
# 接着，你需要把 s 分割成 k 个非空且不相交的子串，并且每个子串都是回文串。
# 请返回以这种方式分割字符串所需修改的最少字符数。
class Solution:
    def palindromePartition(self, s: str, k: int) -> int:
        def cost(l, r):
            ret, i, j = 0, l, r
            while i < j:
                ret += (0 if s[i] == s[j] else 1)
                i += 1
                j -= 1
            return ret

        n = len(s)
        f = [[10 ** 9] * (k + 1) for _ in range(n + 1)]
        f[0][0] = 0
        for i in range(1, n + 1):
            for j in range(1, min(k, i) + 1):
                if j == 1:
                    f[i][j] = cost(0, i - 1)
                else:
                    for i0 in range(j - 1, i):
                        f[i][j] = min(f[i][j], f[i0][j - 1] + cost(i0, i - 1))
        return f[n][k]
# 2193. 得到回文串的最少操作次数----
# 给你一个只包含小写英文字母的字符串 s 。
# 每一次操作，你可以选择s中两个相邻的字符，并将它们交换。
# 请你返回将s 变成回文串的最少操作次数 。
# 注意 ，输入数据会确保 s 一定能变成一个回文串。
class Solution:
    def minMovesToMakePalindrome(self, s: str) -> int:
        ans = 0
        s = list(s)
        while s:
            c = s.pop()
            for i, c0 in enumerate(s):
                if c0 == c:
                    ans += i
                    del s[i]
                    break
            else:
                ans += len(s) // 2
        return ans
s = "aabbc"
s = "aabbbc"
Solution().minMovesToMakePalindrome(s)





#
#
#
#
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
#
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
def 回文____子串_子数组xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
#1745. 回文串分割 IV----3个
# 给你一个字符串 s ，如果可以将它分割成三个 非空 回文子字符串，那么返回 true ，否则返回 false 。
# 输入：s = "abcbdd"输出：true解释："abcbdd" = "a" + "bcb" + "dd"，三个子字符串都是回文的。
# 输入：s = "bcbddxy"输出：false解释：s 没办法被分割成 3 个回文子字符串。
class Solution:
    def checkPartitioning(self, s: str) -> bool:
        isPalindromic = [[False] * len(s) for _ in range(len(s))]
        for i in range(len(s) - 1, -1, -1):
            for j in range(i, len(s)):
                if s[i] != s[j]:
                    isPalindromic[i][j] = False
                elif j - i <= 1 or isPalindromic[i + 1][j - 1]:
                    isPalindromic[i][j] = True
        # print(isPalindromic)
        #
        for i in range(len(s)):#然后再截取3段，判断这3段是否都是回文的
            for j in range(i + 1, len(s) - 1):
                if isPalindromic[0][i]  and isPalindromic[i+1][j]  and isPalindromic[j+1][len(s)-1]:
                    return True
        return False
#剑指 Offer II 020. 回文子字符串的个数
# 注意：本题与主站 647 题相同：https://leetcode-cn.com/problems/palindromic-substrings/
#
#647. 回文子串的数目====连续数目
# 给你一个字符串 s ，请你统计并返回这个字符串中 回文子串 的数目。
# 回文字符串 是正着读和倒过来读一样的字符串。
# 子字符串 是字符串中的由连续字符组成的一个序列。
# 具有不同开始位置或结束位置的子串，即使是由相同的字符组成，也会被视作不同的子串。
# 示例 1：
# 输入：s = "abc"
# 输出：3
# 解释：三个回文子串: "a", "b", "c"
# 示例 2：
# 输入：s = "aaa"
# 输出：6
# 解释：6个回文子串: "a", "a", "a", "aa", "aa", "aaa"
class Solution:
    def countSubstrings(self, s: str):
        dp = [[False] * len(s) for _ in range(len(s))]
        result = 0
        for i in range(len(s)-1, -1, -1):#注意遍历顺序##===================================
            for j in range(i, len(s)):##===================================
                if s[i] == s[j] and (j - i <= 1 or dp[i+1][j-1]):##===================================
                    result += 1
                    dp[i][j] = True
                # if s[i] == s[j]:
                #     if j - i <= 1: #情况一 和 情况二
                #         result += 1
                #         dp[i][j] = True
                #     elif dp[i+1][j-1]: #情况三
                #         result += 1
                #         dp[i][j] = True
        print(dp)####右上角----
        return result
print(Solution().countSubstrings("aaa"))
        # 回文类要分两种情况，奇数个和偶数个，区别是
        # 奇数中心为一个，偶数为两个，因此要分别观察====中心扩展法
         class Solution:####双指针法--
             def countSubstrings(self, s: str) -> int:
                 def find_sym(left,right):
                     cnt = 0
                     while 0<=left<len(s) and 0<=right<len(s) \
                                           and s[left]==s[right] :
                         cnt += 1
                         left-=1
                         right+=1
                     return cnt
                 cnt = 0
                 for i in range(len(s)):
                     cnt += find_sym(i,i)
                     cnt += find_sym(i,i+1)
                 return cnt




# 5.最长回文子串----max子串值----
# 力扣题目链接(opens new window)
# 给你一个字符串 s，找到 s 中最长的回文子串。
# 示例 1：
# 输入：s = "babad"
# 输出："bab"
# 解释："aba" 同样是符合题意的答案。
# 方法一：暴力法
#
# 方法二：中心扩展算法
# 遍历每个字符，左右扩展找到最大的回文，
# 注意有两种情况，一种以一个字符为中心，另一种是以两个字符为中心
class Solution:
    def longestPalindrome(self, s: str) -> str:
        def find_sym(left, right):
            res = ''
            while 0 <= left < len(s) and 0 <= right < len(s) \
                                      and s[left] == s[right]:
                res = s[left:right + 1]
                left -= 1
                right += 1
            return res
        maxlen = 0
        res = ''
        for i in range(len(s)):
            tmp_res = find_sym(i, i)
            if len(tmp_res) > maxlen:
                maxlen = len(tmp_res)
                res = tmp_res
            tmp_res = find_sym(i, i + 1)
            if len(tmp_res) > maxlen:
                maxlen = len(tmp_res)
                res = tmp_res
        return res
# 方法三：DP
class Solution:
    def longestPalindrome(self, s: str) -> str:
        maxlenth = 0
        left = 0
        right = 0
        #
        dp = [[False] * len(s) for _ in range(len(s))]
        for i in range(len(s) - 1, -1, -1):
            for j in range(i, len(s)):
                if s[j] == s[i]:
                    if j-i <= 1    or dp[i + 1][j - 1]:
                        dp[i][j] = True
                ##
                if dp[i][j] and j - i + 1 > maxlenth:##===================================
                    maxlenth = j - i + 1
                    left = i
                    right = j
        return s[left:right + 1]
# 方法四：最长公共子串
#
#
#
#
#409. 最长回文串----贪心算法----长度或者打印##===================================##===================================##===================================##===================================
# 包含大写字母和小写字母的s，返回通过字母构造成的最长回文串长度。
# 在构造过程中，请注意区分大小写。比如"Aa" 不能当做一个回文字符串。
# 输入:s = "abccccdd"输出:7
# 我们可以构造的最长的回文串是"dccaccd", 它的长度是 7。
# 输入:s = "a"输入:1
# 输入:s = "bb"输入: 2
class Solution:
    def longestPalindrome(self, s: str) -> int:
        ans = 0
        count = collections.Counter(s)
        for v in count.values():
            ans += v // 2 * 2
            if ans % 2 == 0 and v % 2 == 1:
                ans += 1
        return ans

#1400. 构造 K 个回文字符串
# 给字符串s和一个整数k 。请你用s字符串中所有字符构造k个非空回文串。
# 如果你可以用s中所有字符构造k个回文字符串，那么请你返回True，否则返回False。
# 输入：s = "annabelle", k = 2输出：true
# 解释：可以用 s 中所有字符构造 2 个回文字符串。
# 一些可行的构造方案包括："anna"+"elble"，"anbna"+"elle"，"anellena"+"b"
# 输入：s = "leetcode", k = 3输出：false
# 解释：无法用 s 中所有字符构造 3 个回文串。
# 输入：s = "true", k = 4输出：true
# 解释：唯一可行的方案是让 s 中每个字符单独构成一个字符串。
# 输入：s = "yzyzyzyzyzyzyzy", k = 2输出：true
# 解释：你只需要将所有的 z 放在一个字符串中，所有的 y 放在另一个字符串中。
class Solution:
    def canConstruct(self, s: str, k: int) -> bool:
        #右边界为字符串的长度
        right = len(s)
        #
        #统计每个字符出现的次数
        occ = collections.Counter(s)
        #左边界为出现奇数次字符的个数
        left = sum(1 for _, v in occ.items() if v%2==1)
        left = max(left, 1)#注意没有出现奇数次字符的特殊情况
        return left <= k <= right




####===================================================================================================================================
# 最短回文子串----为1----没意义
#
#
####===================================================================================================================================
#214. 最短回文串
# 给定s，你可以通过在字符串前面添加字符将其转换为回文串。
# 找到并返回可以用这种方式转换的最短回文串
# 输入：s = "aacecaaa"输出："aaacecaaa"
# 输入：s = "abcd"输出："dcbabcd"
class Solution:#方法二：KMP 算法#=---O(∣s∣)----O(∣s∣)
    def shortestPalindrome(self, s: str) -> str:
        n = len(s)
        fail = [-1] * n
        for i in range(1, n):
            j = fail[i - 1]
            while j != -1 and s[j + 1] != s[i]:
                j = fail[j]
            if s[j + 1] == s[i]:
                fail[i] = j + 1

        best = -1
        for i in range(n - 1, -1, -1):
            while best != -1 and s[best + 1] != s[i]:
                best = fail[best]
            if s[best + 1] == s[i]:
                best += 1
        add = ("" if best == n - 1 else s[best + 1:])
        return add[::-1] + s
    #
    #
    #
    #
    class Solution:
        def shortestPalindrome(self, s: str) -> str:
            '''KMP模板'''
            def prefix_function(s):
                n = len(s)
                pi = [0] * n
                j = 0
                for i in range(1, n):
                    while j > 0 and s[i] != s[j]:  # 当前位置s[i]与s[j]不等
                        j = pi[j - 1]  # j指向之前位置，s[i]与s[j]继续比较

                    if s[i] == s[j]:  # s[i]与s[j]相等，j+1，指向后一位
                        j += 1
                    pi[i] = j
                return pi
            '''主程序'''##===================================
            pi = prefix_function(s + '#' + s[::-1])  # s+'#'+s[n-1,...,0]的前缀函数
            if pi[-1] == len(s):  # 前缀函数的最后一位即为s的最长回文前缀的长度
                return s
            else:
                return s[pi[-1]:][::-1] + s
    class Solution:
        def shortestPalindrome(self, s: str) -> str:
            '''KMP模板'''
            def prefix_function(s):
                n = len(s)
                pi = [0] * n
                j = 0
                for i in range(1, n):
                    while j > 0 and s[i] != s[j]:  # 当前位置s[i]与s[j]不等
                        j = pi[j - 1]  # j指向之前位置，s[i]与s[j]继续比较

                    if s[i] == s[j]:  # s[i]与s[j]相等，j+1，指向后一位
                        j += 1

                    pi[i] = j
                return pi
            '''主程序'''##===================================
            pi = prefix_function(s)#s的前缀函数##===================================
            '''再次基于KMP的思想在s[n-1,...,0]中匹配s'''
            n = len(s)
            j = 0  # 在s[::-1]中匹配模式 s，匹配到的字符数目【记录最后一个位置即可】
            for i in range(n - 1, -1, -1):  # 倒着遍历，即s[n-1,...,0]
                while j > 0 and s[i] != s[j]:
                    j = pi[j - 1]
                if s[i] == s[j]:
                    j += 1

            if j == n:  # 最终的j即为s的最长回文前缀的长度
                return s
            else:
                return s[j:][::-1] + s
# 作者：flix
# 链接：https: // leetcode.cn / problems / shortest - palindrome / solution / by - flix - be4y /
# 来源：力扣（LeetCode）
# 著作权归作者所有。商业转载请联系作者获得授权，非商业转载请注明出处。






def 回文____贪心____破坏回文串xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
#1328. 破坏回文串
# 给你一个由小写英文字母组成的回文字符串palindrome，
# 请其中一个字符用任意小写英文字母替换，使得字典序最小，且不是回文串。
# 请你返回结果字符串。如果无法做到，则返回一个空串。
# 输入：palindrome = "abccba"输出："aaccba"
# 解释：存多种使"abccba"不是回文，例如"zbccba","aaccba",和"abacba" 。
# 在所有方法中，"aaccba" 的字典序最小。
# 输入：palindrome = "a"输出：""
# 解释：不存在替换一个字符使 "a" 变成非回文的方法，所以返回空字符串。
class Solution:#----贪心----
    def breakPalindrome(self, palindrome: str) -> str:
        if len(palindrome) == 1:
            return ''
        s = list(palindrome)
        n = len(s)
        flag =  False
        for i in range(n):
            if s[i] != 'a' and (n%2==0 or n%2!= 0 and i!=n//2):
                s[i] = 'a'
                flag = True
                break
        if not flag:
            s[-1] = 'b'
        return ''.join(s)


####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================



