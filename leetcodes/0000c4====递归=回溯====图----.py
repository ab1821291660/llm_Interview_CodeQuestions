def 递归与回溯xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
def 递归与回溯xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
def 递归与回溯xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
def 递归与回溯xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
from typing import List
def 其他的other____括号生成__Offer17打印从1到最大的n位数xxxx__():
    pass
#22. 括号生成
# 数字 n 代表生成括号的对数，请你设计一个函数，用于能够生成所有可能的并且 有效的 括号组合。
# 输入：n = 3输出：["((()))","(()())","(())()","()(())","()()()"]
# 输入：n = 1输出：["()"]
class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        ans = []
        def backtrack(S, left, right):
            if len(S) == 2 * n:
                ans.append(''.join(S))
                return
            if left < n:#如果左括号数量不大于n，我们可以放一个左括号
                S.append('(')
                backtrack(S, left+1, right)
                S.pop()
            if right < left:#如果右括号数量小于左括号的数量，我们可以放一个右括号
                S.append(')')
                backtrack(S, left, right+1)
                S.pop()
        backtrack([], 0, 0)
        return ans

# 剑指 Offer 17打印从1到最大的n位数
# 输入数字 n，按顺序打印出从 1 到最大的 n 位十进制数。
# 比如输入 3，则打印出 1、2、3 一直到最大的 3 位数 999。
# 输入: n = 1输出: [1,2,3,4,5,6,7,8,9]
class Solution:#----暴力
    def printNumbers(self, n: int) -> List[int]:
        # return list(range(1, 10 ** n))
        res = []
        for i in range(1, 10 ** n):
            res.append(i)
        return res
class Solution:#----全排列+去除高位的0
    def printNumbers(self, n: int) -> [int]:
        def dfs(x):
            if x == n:
                s = ''.join(num[self.start:])
                if s != '0':
                    res.append(int(s))
                if n - self.start == self.nine:
                    self.start -= 1
                return
            for i in range(10):
                if i == 9:
                    self.nine += 1
                num[x] = str(i)
                dfs(x + 1)
            self.nine -= 1

        num = ['0'] * n
        res = []
        self.nine = 0
        self.start = n - 1
        dfs(0)
        return res
#剑指 Offer43为1～n整数中 1出现的次数
# 输入一个整数n,求1～n这n个整数的十进制表示中1出现的次数。
# 12，1～12这些整数中包含1的数字有1、10、11和12，1一共5次。
# 输入：n = 12输出：5   # 输入：n = 13输出：6
class Solution:
    def countDigitOne(self, n: int) -> int:
        #"1"出现的次数 = sum ("1"在各个计数位上出现的次数)
        #从个位开始向最高位统计
        # 3101592将数字拆分为[a...][cur][b...]
        base = 1
        res = 0
        while base <= n:
            a = n // base // 10
            cur = (n // base) % 10
            b = n % base
                    # 一、cur > 1，
                    #          [3101 ] 5 [92]
                    # 变化范围：[0-3101] 1 [0-99]
                    # 总个数：   (a+1)  *  base
            if cur > 1:
                res += (a + 1) * base
                    # 二、cur == 1，
                    #             [310] 1 [592]
                    # 1、变化范围 [0-309] 1 [0-999]
                    #              a    *  base
                    # 2、变化范围 [310]   1 [0-592]
                    #               1   *   (b+1)
                    # 总个数：a *base + (b + 1)
            elif cur == 1:
                res += a * base + b + 1
                    # 三、cur < 1，
                    #           [31] 0 [1592]
                    # 变化范围 [0-30] 1 [0-9999]
                    # 总个数    a     *   base
            else:
                res += a * base
            base *= 10
        return res






193. 有效电话号码
给定一个包含电话号码列表（一行一个电话号码）的文本文件 file.txt，写一个单行bash脚本输出所有有效的电话号码。
你可以假设一个有效的电话号码必须满足以下两种格式： (xxx) xxx-xxxx 或 xxx-xxx-xxxx。（x 表示一个数字）
你也可以假设每行前后没有多余的空格字符。
# 假设 file.txt 内容如下：
# 987-123-4567
# 123 456 7890
# (123) 456-7890
# 你的脚本应当输出下列有效的电话号码：
# 987-123-4567
# (123) 456-7890
最终表达式如下：
^([0-9]{3}-|\([0-9]{3}\) )[0-9]{3}-[0-9]{4}$
grep与awk
grep
grep -P '^([0-9]{3}-|\([0-9]{3}\) )[0-9]{3}-[0-9]{4}$' file.txt
awk/gawk
awk '/^([0-9]{3}-|\([0-9]{3}\) )[0-9]{3}-[0-9]{4}$/' file.txt
或者
gawk '/^([0-9]{3}-|\([0-9]{3}\) )[0-9]{3}-[0-9]{4}$/' file.txt
####
####
# 17. 电话号码的字母组合
class Solution:
    ans = []
    s = ''
    letterMap = {
        '2': 'abc',
        '3': 'def',
        '4': 'ghi',
        '5': 'jkl',
        '6': 'mno',
        '7': 'pqrs',
        '8': 'tuv',
        '9': 'wxyz'
    }
    def backtracking(self, digits,  index):
        if index == len(digits):
            self.ans.append(self.s)
            return
        else:
            letters = self.letterMap[digits[index]]  # 取出数字对应的字符集
            for letter in letters:##===================================
                self.s = self.s + letter#处理
                self.backtracking(digits,  index+1)##===================================
                self.s = self.s[:-1]#回溯
    #
    def letterCombinations(self, digits):
        self.ans.clear()
        if digits == '':
            return self.ans
        self.backtracking(digits, 0)
        return self.ans
# digits = "23"
# result = Solution().letterCombinations(digits)
# print(result)
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
#
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
def 组合xxxxxxxxxxxxxxxx____17电话号码的字母组合():
    pass
# 77. 组合----及优化组合
class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        res=[]
        path=[]
        def backtrack(n,k,startIndex):
            if len(path) == k:
                return res.append(path[:])
            #
            # for i in range(startIndex,n+1):##===================================
            for i in range(startIndex,n-(k-len(path))+2):#优化的地方##===================================
                path.append(i)  #处理节点
                backtrack(n,k,i+1)  #递归##===================================
                path.pop()  #回溯，撤销处理的节点
        backtrack(n,k,1)
        return res
# 216. 组合总和 III
class Solution:
    def combinationSum3(self, k: int, n: int) -> List[List[int]]:
        res = []  #存放结果集
        path = []  #符合条件的结果
        def findallPath(n,k,sum,startIndex):
            if sum > n:
                return#剪枝操作##===================================##===================================
            if sum == n and len(path) == k:#如果path.size() == k 但sum != n 直接返回
                return res.append(path[:])
            #
            for i in range(startIndex,9-(k-len(path))+2):#剪枝操作##===================================##===================================
                path.append(i)
                sum += i
                findallPath(n,k,sum,i+1)#注意i+1调整startIndex##===================================
                sum -= i  #回溯
                path.pop()  #回溯
        findallPath(n,k,0,1)
        return res


# 39. 组合总和
class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        path = []
        def backtrack(candidates,target,sum,startIndex):
            # if sum > target:
            #      return
            if sum == target:
                 return res.append(path[:])
            for i in range(startIndex,len(candidates)):##===================================
                if sum + candidates[i] >target:
                    return#如果sum + candidates[i] > target 就终止遍历
                path.append(candidates[i])
                sum += candidates[i]
                backtrack(candidates,target,sum,i)#startIndex = i表示可以重复读取当前的数##===================================##===================================##===================================##===================================
                sum -= candidates[i]#回溯
                path.pop()#回溯
        candidates = sorted(candidates)#需要排序##===================================##===================================##===================================##===================================
        backtrack(candidates,target,0,0)
        return res
# 40. 组合总和 II--------不包含重复元素--------与上面相比仅仅多了3行----且为i+1
class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        path = []
        def backtrack(candidates,target,sum,startIndex):
            if sum == target:
                return res.append(path[:])
            for i in range(startIndex,len(candidates)):##===================================
                if sum + candidates[i] > target:##===================================##===================================
                    return
                if i > startIndex and candidates[i] == candidates[i-1]:#去重--排过序了##===================================##===================================##===================================##===================================
                    continue#直接用startIndex来去重,要对同一树层使用过的元素进行跳过##===================================##===================================##===================================##===================================
                path.append(candidates[i])
                sum += candidates[i]
                backtrack(candidates,target,sum,i+1)#i+1:每个数字在每个组合中只能使用一次##===================================
                sum -= candidates[i]
                path.pop()
        candidates = sorted(candidates)  #首先把给candidates排序，让其相同的元素都挨在一起。##===================================##===================================##===================================##===================================
        backtrack(candidates,target,0,0)
        return res
# # candidates = [2,5,2,1,2]
# # result = Solution().combinationSum2(candidates,5)
# candidates = [2,2,1,2]
# result = Solution().combinationSum2(candidates,5)
# print(result)
####回溯 使用used
class Solution:
    def backtracking(self, candidates, target, total, startIndex, used, path, result):
        if total == target:
            result.append(path[:])
            return
        for i in range(startIndex, len(candidates)):
            # 对于相同的数字，只选择第一个未被使用的数字，跳过其他相同数字
            if i > startIndex and candidates[i] == candidates[i - 1] and not used[i - 1]:
                continue

            if total + candidates[i] > target:
                break

            total += candidates[i]
            path.append(candidates[i])
            used[i] = True
            self.backtracking(candidates, target, total, i + 1, used, path, result)
            used[i] = False
            total -= candidates[i]
            path.pop()

    def combinationSum2(self, candidates, target):
        used = [False] * len(candidates)
        result = []
        candidates.sort()
        self.backtracking(candidates, target, 0, 0, used, [], result)
        return result
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
#
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
def 数组__分割xxxxxxxxxxxxxxxx____131分割回文串__的总个数____93复原IP地址____():
    pass
# 131. 分割回文串----双指针法
#给你一个字符串s，请你将s分割成一些子串，使每个子串都是回文串。返回s所有可能的分割方案。
# 回文串是正着读和反着读都一样的字符串。
# 输入：s = "aab"输出：[["a","a","b"],["aa","b"]]
# 输入：s = "a"输出：[["a"]]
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
                # dp = [[False] * len(s) for _ in range(len(s))]
                # result = 0
                # for i in range(len(s) - 1, -1, -1):  # 注意遍历顺序##===================================
                #     for j in range(i, len(s)):  ##===================================
                #         if s[i] == s[j] and (j - i <= 1 or dp[i + 1][j - 1]):  ##===================================
                #             result += 1
                #             dp[i][j] = True
    def partition(self, s: str) -> List[List[str]]:
        res = []
        path = []  #放已经回文的子串
        def backtrack(s,startIndex):
            if startIndex == len(s):#如果起始位置已大于s的大小，说明已经找到了一组方案了##===================================##===================================##===================================##===================================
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
# class Solution:
#     def partition(self, s: str) -> List[List[str]]:
#         result = []
#         isPalindrome = [[False] * len(s) for _ in range(len(s))]  # 初始化isPalindrome矩阵
#         self.computePalindrome(s, isPalindrome)
#         self.backtracking(s, 0, [], result, isPalindrome)
#         return result
#     def backtracking(self, s, startIndex, path, result, isPalindrome):
#         if startIndex >= len(s):
#             result.append(path[:])
#             return
#         for i in range(startIndex, len(s)):
#             if isPalindrome[startIndex][i]:   # 是回文子串
#                 substring = s[startIndex:i + 1]
#                 path.append(substring)
#                 self.backtracking(s, i + 1, path, result, isPalindrome)  # 寻找i+1为起始位置的子串
#                 path.pop()           # 回溯过程，弹出本次已经添加的子串
#     def computePalindrome(self, s, isPalindrome):##===================================##===================================##===================================##===================================
#         for i in range(len(s) - 1, -1, -1):  # 需要倒序计算，保证在i行时，i+1行已经计算好了
#             for j in range(i, len(s)):
#                 if j == i:
#                     isPalindrome[i][j] = True
#                 elif j - i == 1:
#                     isPalindrome[i][j] = (s[i] == s[j])
#                 else:
#                     isPalindrome[i][j] = (s[i] == s[j] and isPalindrome[i+1][j-1])
# s = "aab"
# result = Solution().partition(s)
# print(result)
#
#
#132. 分割回文串 II####----最小次数dp
# 给你一个字符串s，请你将s分割成一些子串，使每个子串都是回文。
# 返回符合要求的最少分割次数 。
# 输入：s = "aab"输出：1
# 解释：只需一次分割就可将 s 分割成 ["aa","b"] 这样两个回文子串。
# 输入：s = "a"输出：0
# 输入：s = "ab"输出：1
class Solution:
    def minCut(self, s: str) -> int:
        isPalindromic=[[False]*len(s) for _ in range(len(s))]
        for i in range(len(s)-1,-1,-1):
            for j in range(i,len(s)):
                if s[i]==s[j]  and(j-i<=1 or isPalindromic[i+1][j-1]):
                    isPalindromic[i][j] = True
                # if s[i]!=s[j]:
                #     isPalindromic[i][j] = False
                # elif  j-i<=1 or isPalindromic[i+1][j-1]:
                #     isPalindromic[i][j] = True
        #
        dp=[len(s)]*len(s)#[sys.maxsize]*len(s)
        dp[0]=0
        for i in range(1,len(s)):
            if isPalindromic[0][i]:
                dp[i]=0
                continue
            for j in range(0,i):
                if isPalindromic[j+1][i]==True:
                    dp[i]=min(dp[i], dp[j]+1)
        return dp[-1]
#
class Solution:#----官方----
    def minCut(self, s: str) -> int:
        n = len(s)
        g = [[True] * n for _ in range(n)]
        for i in range(n - 1, -1, -1):
            for j in range(i + 1, n):
                g[i][j] = (s[i] == s[j]) and g[i + 1][j - 1]
        #
        f = [float("inf")] * n
        for i in range(n):
            if g[0][i]:
                f[i] = 0
            else:
                for j in range(i):
                    if g[j + 1][i]:
                        f[i] = min(f[i], f[j] + 1)
        return f[n - 1]







# 93. 复原 IP 地址
class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        res = []
        path = [] # 存放分割后的字符
        # 判断数组中的数字是否合法
        def isValid(p):
            if p == '0':
                return True # 解决"0000"
            if p[0] == '0':
                return False
            if int(p) > 0 and int(p) <256:
                return True
            return False

        def backtrack(s, startIndex):
            if len(s) > 12:
                return  # 字符串长度最大为12
            if len(path) > 4:
                return  # 字符串长度最大为12
            if len(path) == 4 and startIndex == len(s): # 确保切割完，且切割后的长度为4##===================================##===================================##===================================##===================================
                return res.append(".".join(path[:])) # 字符拼接
            #
            #
            for i in range(startIndex, len(s)):
                if len(s) - startIndex > 3*(4 - len(path)):#剪枝，剩下的字符串大于允许的最大长度则跳过
                    continue##===================================
                p = s[startIndex:i+1]##===================================
                if isValid(p): # 判断字符是否有效
                    path.append(p)
                else:
                     continue
                backtrack(s, i+1) # 寻找i+1为起始位置的子串
                path.pop()
        backtrack(s, 0)
        return res
# s = "25525511135"
# result = Solution().restoreIpAddresses(s)
# print(result)

BM85 验证IP地址
题目主要信息：
IPv4只有十进制数和分割点，其中数字在0-255之间，共4组，且不能有零开头的非零数，不能缺省
IPv6由8组16进制数组成，会出现a-fA-F，通过冒号分割，不可缺省，可以零开头，或者为一个单独零，每组最多4位。
class Solution:
    def isIPv4(self, IP: str):
        s = IP.split('.')
        # IPv4必定为4组
        if len(s) != 4:
            return False
        for i in range(len(s)):
            # 不可缺省，有一个分割为零，说明两个点相连
            if len(s[i]) == 0:
                return False
            # 比较数字位数及不为零时不能有前缀零
            if len(s[i]) < 0 or len(s[i]) > 3 or (s[i][0] == '0' and len(s[i]) != 1):
                return False
            # 遍历每个分割字符串，必须为数字
            for j in range(len(s[i])):
                if s[i][j] < '0' or s[i][j] > '9':
                    return False
            # 转化为数字比较，0-255之间
            num = int(s[i])
            if num < 0 or num > 255:
                return False
        return True

    def isIPv6(self, IP: str):
        s = IP.split(':')
        # IPv6必定为8组
        if len(s) != 8:
            return False
        for i in range(len(s)):
            # 每个分割不能缺省，不能超过4位
            if len(s[i]) == 0 or len(s[i]) > 4:
                return False
            for j in range(len(s[i])):
                # 不能出现a-fA-F以外的大小写字符
                if not (s[i][j].isdigit() or s[i][j] >= 'a' and s[i][j] <= 'f' or s[i][j] >= 'A' and s[i][j] <= 'F'):
                    return False
        return True

    def solve(self, IP: str) -> str:
        if len(IP) == 0:
            return "Neither"
        if Solution.isIPv4(self, IP):
            return "IPv4"
        elif Solution.isIPv6(self, IP):
            return "IPv6"
        return "Neither"


####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
def 子序列__子集xxxxxxxxxxxxxxxx____491递增子序列():
    pass
#第78题. 子集
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        path = []
        def backtrack(nums,startIndex):
            res.append(path[:])  #收集子集，要放在终止添加的上面，否则会漏掉自己
            # if (startIndex >= len(nums)):#终止条件可以不加##===================================
            #     return
            #
            #
            for i in range(startIndex,len(nums)):#当startIndex已经大于数组的长度了，就终止了，for循环本来也结束了，所以不需要终止条件
                path.append(nums[i])
                backtrack(nums,i+1)##===================================
                path.pop()
        backtrack(nums,0)
        return res

#第90题.子集II--------与上面相比仅仅多了3行
class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        path = []
        def backtrack(nums,startIndex):
            res.append(path[:])
            #
            #
            for i in range(startIndex,len(nums)):
                if i > startIndex and nums[i] == nums[i - 1]:#我们要对同一树层使用过的元素进行跳过--------#去重--排过序了##===================================##===================================
                    continue##===================================##===================================##===================================##===================================
                path.append(nums[i])
                backtrack(nums,i+1)##===================================
                path.pop()
        nums = sorted(nums)#去重需要排序##===================================##===================================##===================================##===================================
        backtrack(nums,0)
        return res
 ## 利用used数组去重
class Solution:
    def subsetsWithDup(self, nums):
        result = []
        path = []
        used = [False] * len(nums)
        nums.sort()  # 去重需要排序
        self.backtracking(nums, 0, used, path, result)
        return result
    def backtracking(self, nums, startIndex, used, path, result):
        result.append(path[:])  # 收集子集
        for i in range(startIndex, len(nums)):
            # used[i - 1] == True，说明同一树枝 nums[i - 1] 使用过
            # used[i - 1] == False，说明同一树层 nums[i - 1] 使用过
            # 而我们要对同一树层使用过的元素进行跳过
            if i > 0 and nums[i] == nums[i - 1] and not used[i - 1]:
                continue
            path.append(nums[i])
            used[i] = True
            self.backtracking(nums, i + 1, used, path, result)
            used[i] = False
            path.pop()


# 491. 递增子序列
# 给你一个整数数组 nums ，找出并返回所有该数组中不同的递增子序列，
# 递增子序列中 至少有两个元素 。你可以按 任意顺序 返回答案。
# 数组中可能含有重复元素，如出现两个整数相等，也可以视作递增序列的一种特殊情况。
# 输入：nums = [4,6,7,7]
# 输出：[[4,6],[4,6,7],[4,6,7,7],[4,7],[4,7,7],[6,7],[6,7,7],[7,7]]
# 输入：nums = [4,4,3,2,1]输出：[[4,4]]
class Solution:
    def findSubsequences(self, nums: List[int]) -> List[List[int]]:
        res = []
        path = []
        def backtrack(nums,startIndex):
            repeat = []#这里使用数组来进行去重操作,uset只负责本层！##===================================#去重
            if len(path) >=2:
                res.append(path[:])#注意这里不要加return，要取树上的节点
            #
            #
            for i in range(startIndex,len(nums)):
                if nums[i] in repeat:##===================================#去重
                    continue
                if len(path) >= 1:
                    if nums[i] < path[-1]:
                        continue
                repeat.append(nums[i])##===================================#去重#记录这个元素在本层用过了，本层后面不能再用了
                #
                path.append(nums[i])
                backtrack(nums,i+1)##===================================
                path.pop()
        backtrack(nums,0)
        return res






####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
def 全排列xxxxxxxxxxxxxxxx____Offer38字符串的排列____60排列序列_31下一个排列__第k个排列():
    pass
# 46. 全排列-------无重复#此时说明找到了一组
class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        # if not nums:
        #     return []
        res = []  #存放符合条件结果的集合
        path = []  #用来存放符合条件的结果
        used = []  #用来存放已经用过的数字##===================================#去重
        def backtrack(nums,used):
            if len(path) == len(nums):
                return res.append(path[:])  #此时说明找到了一组
            #
            for i in range(len(nums)):##===================================
                if nums[i] in used:##===================================#去重
                    continue#used里已经收录的元素，直接跳过##===================================#去重
                used.append(nums[i])##===================================#去重
                #
                path.append(nums[i])
                backtrack(nums,used)##===================================
                path.pop()
                #
                used.pop()##===================================#去重
        backtrack(nums,used)#backtrack(sorted(nums),)
        return res





# 47. 全排列 II-------有重复====通用--##===================================##===================================##===================================##===================================
# 给定一个可包含重复数字的序列 nums ，按任意顺序 返回所有不重复的全排列。
# 输入：nums = [1,1,2]输出：[[1,1,2],[1,2,1],[2,1,1]]
# 输入：nums = [1,2,3]输出：[[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res = []
        path = []
        used = [0] * len(nums)
        def backtracking(nums):
            if len(path) == len(nums):
                return res.append(path[:])
            #
            for i in range(len(nums)):
                # if not used[i]:
                #     if i>0 and nums[i] == nums[i-1]  and not used[i-1]:
                #       continue
                    if used[i]==1 or (i > 0 and nums[i] == nums[i-1] and  used[i-1]==1):
                        continue
                    used[i] = 1
                    #
                    path.append(nums[i])
                    backtracking(nums)
                    path.pop()
                    #
                    used[i] = 0
        backtracking(sorted(nums))#记得给nums排序
        return res
# 47. 全排列 II-------有重复
# 给定一个可包含重复数字的序列 nums ，按任意顺序 返回所有不重复的全排列。
# 输入：nums = [1,1,2]输出：[[1,1,2],[1,2,1],[2,1,1]]
# 输入：nums = [1,2,3]输出：[[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
        # class Solution:
        #     def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        #         # if not nums:
        #         #     return []
        #         res = []
        #         path = []
        #         used = [0] * len(nums)##===================================#去重
        #         def backtracking(nums):
        #             if len(path) == len(nums):
        #                 return res.append(path[:])
        #             #
        #             for i in range(len(nums)):
        #                 if not used[i]:##===================================#去重
        #                     if i>0 and nums[i] == nums[i-1]  and not used[i-1]:##===================================#去重
        #                         continue##===================================#去重
        #                     used[i] = 1##===================================#去重
        #                     #
        #                     path.append(nums[i])
        #                     backtracking(nums)
        #                     path.pop()
        #                     #
        #                     used[i] = 0##===================================#去重
        #         backtracking(sorted(nums))#记得给nums排序##===================================##===================================##===================================##===================================
        #         return res
        # nums = [1,1,2]
        # res = Solution().permuteUnique(nums)
        # print(res)#[[1, 1, 2], [1, 2, 1], [2, 1, 1]]
# nums = [1,1,2]
# res = Solution().permuteUnique(nums)
# print(res)#[[1, 1, 2], [1, 2, 1], [2, 1, 1]]


#剑指 Offer 38. 字符串的排列
# 输入一个字符串，打印出该字符串中字符的所有排列。
# 你可以以任意顺序返回这个字符串数组，但里面不能有重复元素。
# 输入：s = "abc"输出：["abc","acb","bac","bca","cab","cba"]
class Solution:
    def permutation(self, s: str) -> List[str]:
        nums = list(s)##===================================
        res = []
        path = []
        used = [0] * len(nums)
        def backtracking(nums):
            if len(path) == len(nums):
                return res.append(''.join(path[:]))##===================================
            #
            for i in range(len(nums)):
                # if not used[i]:
                #     if i>0 and nums[i] == nums[i-1]  and not used[i-1]:
                #       continue
                    if used[i]==1 or (i > 0 and nums[i] == nums[i-1] and  used[i-1]==1):
                        continue
                    used[i] = 1
                    #
                    path.append(nums[i])
                    backtracking(nums)
                    path.pop()
                    #
                    used[i] = 0
        backtracking(sorted(nums))#记得给nums排序
        return res
# class Solution:
#     def permutation(self, s: str) -> List[str]:
#         c, res = list(s), []
#         def dfs(x):
#             if x == len(c) - 1:
#                 res.append(''.join(c))   # 添加排列方案
#                 return
#             dic = set()
#             for i in range(x, len(c)):
#                 if c[i] in dic: continue # 重复，因此剪枝
#                 dic.add(c[i])
#                 c[i], c[x] = c[x], c[i]  # 交换，将 c[i] 固定在第 x 位
#                 dfs(x + 1)               # 开启固定第 x + 1 位字符
#                 c[i], c[x] = c[x], c[i]  # 恢复交换
#         dfs(0)
#         return res


#60排列序列__31下一个排列_第k个排列
# 给出集合[1,2,3,...,n]，其所有元素共有n!种排列。
# 按大小顺序列出所有排列情况，并一一标记，当n=3时,所有排列如下：
# "123"
# "132"
# "213"
# "231"
# "312"
# "321"
# 给定n和k，返回第k个排列。
# 输入：n = 3, k = 3输出："213"
# 输入：n = 4, k = 9输出："2314"
# 输入：n = 3, k = 1输出："123"
# class Solution:#解法一：暴力法--每一次都获取下一个排列
#     def getPermutation(self, n: int, k: int) -> str:
#         nums = [i for i in range(1, n+1)]
#         for i in range(k-1):
#             self.permute(nums)
#         return "".join([str(i) for i in nums])
#     def permute(self, nums: list)->None:####下一个排列
#         ####run = False
#         for i in range(len(nums)-1, 0, -1):
#             if nums[i] > nums[i-1]:
#                 for k in range(len(nums)-1, 0, -1):
#                     if nums[k]>nums[i-1]:
#                         nums[k], nums[i-1] = nums[i-1], nums[k]
#                         nums[i:] = nums[i:][::-1]
#                         return
class Solution:#参考全排序----通用----
    def getPermutation(self, n: int, k: int) -> str:
        nums = [i for i in range(1,n+1)]
        res = []
        path = []
        used = [0] * len(nums)
        def backtracking(nums):
            if len(path) == len(nums):
                return res.append(path[:])
            #
            for i in range(len(nums)):
                # if not used[i]:
                #     if i>0 and nums[i] == nums[i-1] and not used[i-1]:
                #       continue
                    if used[i]==1 or (i > 0 and nums[i]==nums[i-1]
                                             and  used[i-1]==1):
                        continue
                    used[i] = 1
                    #
                    path.append(nums[i])
                    backtracking(nums)
                    path.pop()
                    #
                    used[i] = 0
        backtracking(sorted(nums))#记得给nums排序
        return ''.join([str(i) for i in res[k-1]])##===================================
        class Solution:#----##===================================##===================================##===================================##===================================
            def getPermutation(self, n: int, k: int) -> str:
                nums = [str(i) for i in range(1,n+1)]
                factor = [0,1]#计算factor[k]=k!
                for i in range(2,n+1):
                    factor.append(factor[-1]*i)
                #
                ans = ''
                # 逐次计算每一位的数字
                def dfs(nums, n, k, ans):
                    if n==1:
                        return ans+nums[0]
                    pos=1
                    # 这里pos范围和k保持一致 k也是从1开始
                    for pos in range(1,n+1):
                        if k>factor[n-1]*(pos-1) and k<=factor[n-1]*pos:
                            break
                    ans+=nums[pos-1]
                    # 这里需要注意是 nums[0:(pos-1)]+nums[pos:]
                    return dfs(nums[0:(pos-1)]+nums[pos:],    n-1,
                                     k-(pos-1)*factor[n-1],    ans)
                return dfs(nums, n, k, ans)
        # class Solution {#组合----ava
        #     public String getPermutation(int n, int k) {
        #             int[] nums = new int[n];//生成nums数组
        #             for (int i = 0; i < n; i++) nums[i] = i + 1;
        #             boolean[] used = new boolean[n];//记录当前的索引的数是否被使用过
        #             return dfs(nums, new ArrayList<String>(), used, 0, n, k);
        #         }
        #         /**
        #         * @param nums      源数组
        #         * @param levelList 每一层的选择
        #         * @param used      数组的元素是否被使用过
        #         * @param depth     深度，也就是当前使用的元素的索引
        #         * @param n         上限值
        #         * @param k         第k个
        #         * @return 第k个排列
        #         */
        #         private String dfs(int[] nums, List<String> levelList, boolean[] used, int depth, int n, int k) {
        #             if (depth == n) {//触发出口条件，开始收集结果集
        #                 StringBuilder res = new StringBuilder();
        #                 for (String s : levelList) res.append(s);
        #                 return res.toString();
        #             }
        #             int cur = factorial(n-depth-1);//当前的depth也就是索引，有多少排列数
        #             for (int i = 0; i < n; i++) {
        #                 if (used[i]) continue;//当前元素被使用过，做剪枝
        #                 if (cur < k) {//当前的排列组合数小于k，说明就算这一层排完了，也到不了第k个，剪枝
        #                     k -= cur;
        #                     continue;
        #                 }
        #                 levelList.add(nums[i] + "");//list收的是string类型
        #                 used[i] = true;//当前元素被使用过标记
        #                 return dfs(nums, levelList, used, depth + 1, n, k);
        #             }
        #             return null;
        #         }
        #         //返回n的阶乘，如3!=3*2*1=6
        #         private int factorial(int n) {
        #             int res = 1;
        #             while (n > 0) {
        #                 res *= n--;
        #             }
        #             return res;
        #         }
        # }




# 31. 下一个排列
# 整数数组的 下一个排列 是指其整数的下一个字典序更大的排列。
# 输入：nums = [1,2,3]输出：[1,3,2]
# 输入：nums = [3,2,1]输出：[1,2,3]
# 输入：nums = [1,1,5]输出：[1,5,1]
# 给你一个整数数组 nums ，找出 nums 的下一个排列。
# 必须 原地 修改，只允许使用额外常数空间。
# [1,2,3]
# [1,3,2]
# [2,1,3]
# [2,3,1]
# [3,1,2]
# [3,2,1]
# 这样，排列 [2,3,1]的下一个排列即为 [3,1,2]。##========
# 特别的，最大的排列 [3,2,1]的下一个排列为最小的排列 [1,2,3]##========
#翻译过来：
# 先找出最大的索引k满足 nums[k] < nums[k+1]，不存在翻转整个数组；
# 再找出另一个最大索引 l 满足 nums[l] > nums[k]；
# 交换 nums[l] 和 nums[k]；
# 最后翻转 nums[k+1:]。
# #
# 比如 nums = [1,2,7,4,3,1]，下一个排列是什么？
# 我们找到第一个最大索引是 nums[1] = 2
# 再找到第二个最大索引是 nums[4] = 3
# 交换，nums = [1,3,  7,4,2,1];
#
# 翻转，nums = [1,3,  1,2,4,7]
# 时间复杂度：O(n)O(n)----空间复杂度：O(1)O(1)
class Solution:
    def nextPermutation(self, nums: List[int]) -> None:
        firstIndex = -1
        n = len(nums)
        def reverse(nums, i, j):
            while i < j:
                nums[i],nums[j] = nums[j], nums[i]
                i += 1
                j -= 1
        for i in range(n-2, -1, -1):
            if nums[i] < nums[i+1]:
                firstIndex = i
                break
        #print(firstIndex)
        if firstIndex == -1:
            reverse(nums, 0, n-1)
            return
        secondIndex = -1
        for i in range(n-1, firstIndex, -1):
            if nums[i] > nums[firstIndex]:
                secondIndex = i
                break
        nums[firstIndex],nums[secondIndex] = \
             nums[secondIndex], nums[firstIndex]
        reverse(nums, firstIndex+1, n-1)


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
def ____322重新安排行程____xxxxxxxx():
    pass
# 332. 重新安排行程
#图论====深度优先的的的的回溯法--------#只要找到一个就可以返回了
from collections import defaultdict
class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        tickets_dict = defaultdict(list)#defaultdict(<class 'list'>=={'JFK': ['SFO','ATL'],  'SFO': ['ATL'],  'ATL': ['JFK','SFO']})
        for item in tickets:
            tickets_dict[item[0]].append(item[1])#{'JFK': ['SFO', 'ATL'],    'SFO': ['ATL'],    'ATL': ['JFK', 'SFO']})
        path = ["JFK"]
        def backtracking(start_point):
            if len(path) == len(tickets) + 1:
                return True
            #
            tickets_dict[start_point].sort()#{'JFK': ['ATL', 'SFO'],     'SFO': ['ATL'],     'ATL': ['JFK', 'SFO']})##===================================##===================================
            for _ in tickets_dict[start_point]:
                #必须及时删除，避免出现死循环
                end_point = tickets_dict[start_point].pop(0)
                #
                #
                path.append(end_point)
                if backtracking(end_point):#只要找到一个就可以返回了##===================================
                    return True
                path.pop()
                #
                #
                tickets_dict[start_point].append(end_point)
        backtracking("JFK")
        return path
# tickets = [["JFK","SFO"],["JFK","ATL"],["SFO","ATL"],["ATL","JFK"],["ATL","SFO"]]
# res = Solution().findItinerary(tickets)           #['JFK', 'ATL', 'JFK', 'SFO', 'ATL', 'SFO']
# print(res)#[[1, 1, 2], [1, 2, 1], [2, 1, 1]]#输出：["JFK","ATL","JFK","SFO","ATL","SFO"]




def ____棋盘xxxxxxxxxxxxxxxx____N皇后____解数独_36有效的数独____xxxxxxxx():
    pass
#51. N 皇后----个数
# 按照国际象棋的规则，皇后可以攻击与之处在同一行或同一列或同一斜线上的棋子。
# n 皇后问题 研究的是如何将 n 个皇后放置在 n×n 的棋盘上，并且使皇后彼此之间不能相互攻击。
# 给你一个整数 n ，返回所有不同的 n 皇后问题 的解决方案。
# 每一种解法包含一个不同的 n 皇后问题 的棋子放置方案，该方案中 'Q' 和 '.' 分别代表了皇后和空位。
# 输入：n = 4输出：[[".Q..","...Q","Q...","..Q."],["..Q.","Q...","...Q",".Q.."]]
# 解释：如上图所示，4 皇后问题存在两个不同的解法。
# 输入：n = 1输出：[["Q"]]
#
#52. N皇后 II----打印出来
# n 皇后问题 研究的是如何将 n 个皇后放置在 n × n 的棋盘上，并且使皇后彼此之间不能相互攻击。
# 给你一个整数 n ，返回 n 皇后问题 不同的解决方案的数量。
# 输入：n = 4输出：2
# 解释：如上图所示，4 皇后问题存在两个不同的解法。
# 输入：n = 1输出：1
class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        if not n:
            return []
        board = [['.'] * n for _ in range(n)]
        res = []
        def isVaild(board,row, col):
            #判断同一列是否冲突
            for i in range(len(board)):
                if board[i][col] == 'Q':
                    return False
            ##===================================
            # 判断左上角是否冲突
            i = row -1
            j = col -1
            while i>=0 and j>=0:
                if board[i][j] == 'Q':
                    return False
                i -= 1
                j -= 1
            ##===================================
            # 判断右上角是否冲突
            i = row - 1
            j = col + 1
            while i>=0 and j < len(board):
                if board[i][j] == 'Q':
                    return False
                i -= 1
                j += 1
            return True


        def backtracking(board, row):
            if row == n:#终止条件----#如果走到最后一行，说明已经找到一个解
                temp_res = []
                for temp in board:
                    temp_str = "".join(temp)
                    temp_res.append(temp_str)
                return res.append(temp_res)
            for col in range(n):##===================================
                if not isVaild(board, row, col):
                    continue
                board[row][col] = 'Q'
                backtracking(board, row+1)#row+1##===================================
                board[row][col] = '.'
        backtracking(board, 0)
        return res####len(res)
# tickets = 1#[['Q']]   #[]    #[]   #[['.Q..', '...Q', 'Q...', '..Q.'], ['..Q.', 'Q...', '...Q', '.Q..']]
# res = Solution().solveNQueens(tickets)           #['JFK', 'ATL', 'JFK', 'SFO', 'ATL', 'SFO']
# print(res)#[[1, 1, 2], [1, 2, 1], [2, 1, 1]]#输出：["JFK","ATL","JFK","SFO","ATL","SFO"]





#36有效的数独
# 只需要根据以上规则，验证已经填入的数字是否有效即可。
# 空白格用 '.' 表示。
# 输入：board =
# [["5","3",".",".","7",".",".",".","."]
# ,["6",".",".","1","9","5",".",".","."]
# ,[".","9","8",".",".",".",".","6","."]
# ,["8",".",".",".","6",".",".",".","3"]
# ,["4",".",".","8",".","3",".",".","1"]
# ,["7",".",".",".","2",".",".",".","6"]
# ,[".","6",".",".",".",".","2","8","."]
# ,[".",".",".","4","1","9",".",".","5"]
# ,[".",".",".",".","8",".",".","7","9"]]
# 输出：true
class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # 0: row, 1: column, 2: square
        record = {0:defaultdict(set),
                  1:defaultdict(set),
                  2:defaultdict(set)}
        n = len(board)
        m = sqrt(n)
        for i in range(n):
            for j in range(n):
                if board[i][j] == '.':
                    continue
                if board[i][j] in record[0][i] \
                    or board[i][j] in record[1][j]:
                    return False
                sq = i // m * m + j // m
                if board[i][j] in record[2][sq]:
                    return False
                record[0][i].add(board[i][j])
                record[1][j].add(board[i][j])
                record[2][sq].add(board[i][j])
        return True
class Solution:
    def isValid(self, flatList):
        cnt = Counter("".join(flatList))
        for k, v in cnt.items():
            if k != '.' and v > 1:
                return False
        return True
    def isValidSudoku(self, board) -> bool:
        border = [[0, 3], [3, 6], [6, 9]]
        # 1.遍历每一行
        for i in range(9):
            if not self.isValid(board[i]):
                return False
        # 2. 遍历每一列, 不能采取类似numpy索引board[:][j]
        for j in range(9):
            tmp = [board[i][j] for i in range(9)]
            if not self.isValid(tmp):
                return False
        # 3. 遍历每一宫
        for i in border:
            for j in border:
                Gong = board[i[0]:i[1]]
                flatGong = [Gong[m][n] for m in range(3)
                            for n in range(j[0], j[1])]
                # print(flatGong)
                if not self.isValid(flatGong):
                    return False
        return True




# 37. 解数独
class Solution:
    def solveSudoku(self, board: List[List[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        def isValid(row,col,val,board):
            for i in range(9):  #判断行里是否重复
                if board[row][i] == str(val):
                    return False
            for j in range(9):  #判断列里是否重复
                if board[j][col] == str(val):
                    return False
            startRow = (row // 3) * 3
            startcol = (col // 3) * 3
            for i in range(startRow,startRow + 3):  #判断9方格里是否重复
                for j in range(startcol,startcol + 3):
                    if board[i][j] == str(val):
                        return False
            return True


        def backtrack(board):
            for i in range(len(board)):  #遍历行
                for j in range(len(board[0])):  #遍历列
                    if board[i][j] != ".":
                        continue
                    for k in range(1,10):##===================================#(i, j)这个位置放k是否合适
                        if isValid(i,j,k,board):
                            board[i][j] = str(k)
                            if backtrack(board): ##===================================##===================================##===================================##===================================
                                return True#如果找到合适一组立刻返回##===================================##===================================##===================================##===================================
                            board[i][j] = "."
                    return False#9个数都试完了，都不行，那么就返回false##===================================##===================================##===================================##===================================
            return True#遍历完没有返回false，说明找到了合适棋盘位置了
        backtrack(board)



####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
#
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
def 递归与回溯xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
def 递归与回溯xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
def 递归与回溯xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
def 递归与回溯xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass




#LCP 03. 机器人大冒险
# 力扣团队买了一个可编程机器人，机器人初始位置在原点(0, 0)。
# 小伙伴事先给机器人输入一串指令command，机器人就会无限循环指令。指令有两种：
# U: 向y轴正方向移动一格
# R: 向x轴正方向移动一格。
# 在xy平面上还有一些障碍物，他们的坐标用obstacles表示。机器人一旦碰到障碍物就会被损毁。
# 给定终点坐标(x, y)，返回机器人能否完好地到达终点。如果能，返回true；否则返回false。
# 输入：command = "URR", obstacles = [], x = 3, y = 2  输出：true
# 解释：U(0, 1) -> R(1, 1) -> R(2, 1) -> U(2, 2) -> R(3, 2)。
class Solution:
    def robot(self, command: str, obstacles: List[List[int]], x: int, y: int) -> bool:
        xi = 0
        yi = 0
        # 计算第一次执行完command后, 走过的所有坐标
        first_coor = [[0, 0]]
        for c in command:
            if c == 'R':
                xi += 1
            else:
                yi += 1
            first_coor.append([xi, yi])
        # 此时(xi, yi)也代表着初次command执行结束时走到的最后一个坐标
        # 走到目标点所需要的循环次数
        circle = min(x // xi, y // yi)
        if [x - xi * circle, y - yi * circle] not in first_coor:
            return False
        #
        # 对每个阻碍点逐个判断，是否会走到它
        for obstacle in obstacles:
            ob_x, ob_y = obstacle[0], obstacle[1]
            # 走到阻碍点所需要的循环数（若是能走到的话）
            circle = min(ob_x // xi, ob_y // yi)
            # 判断是否会走到这个阻碍点，注意在终点之后的阻碍点可以忽略
            if ob_x <= x and ob_y <= y \
                    and [ob_x - xi * circle, ob_y - yi * circle] in first_coor:
                return False
        return True
#
#657. 机器人能否返回原点
# 在二维平面上，有一个机器人从原点(0, 0)开始。给出它的移动顺序，
# 判断这个机器人在完成移动后是否在 (0, 0) 处结束。
# 移动顺序由字符串 moves 表示。字符 move[i] 表示其第 i 次移动。
# 机器人的有效动作有 R（右），L（左），U（上）和 D（下）。
# 如果机器人在完成所有动作后返回原点，则返回 true。否则，返回 false。
# 输入: moves = "UD"输出: true
# 解释：机器人向上移动一次，然后向下移动一次。所有动作都具有相同的幅度，因此它最终回到它开始的原点。因此，我们返回 true。
# 输入: moves = "LL"输出: false
# 解释：机器人向左移动两次。它最终位于原点的左侧，距原点有两次 “移动” 的距离。我们返回 false，因为它在移动结束时没有返回原点。
class Solution:
    def judgeCircle(self, moves: str) -> bool:
        x = 0#----O(n)----O(1)
        y = 0
        for i in range(len(moves)):
            if (moves[i] == 'U'):
                y += 1
            if (moves[i] == 'D'):
                y -= 1
            if (moves[i] == 'L'):
                x += 1
            if (moves[i] == 'R'):
                x -= 1
        return x == 0 and y == 0
#
# 874. 模拟行走机器人
#从点(0,0)处开始出发，面向北方。该机器人可以接收以下三种类型的命令commands ：
# -2 ：向左转 90 度
# -1 ：向右转 90 度
# 1 <= x <= 9 ：向前移动 x 个单位长度
# 网格上有一些格子被视为障碍物obstacles。第i个障碍物位于网格点obstacles[i]=(xi,yi)。
# 机器人无法走到障碍物上，它将会停留在障碍物的前一个网格方块上，但仍然可以继续尝试。
# 返回从原点到机器人所有经过的路径点（坐标为整数）的最大欧式距离的平方。
# 注意：
# 北表示 +Y 方向。
# 东表示 +X 方向。
# 南表示 -Y 方向。
# 西表示 -X 方向。
# 输入：commands = [4,-1,4,-2,4], obstacles = [[2,4]]
# 输出：65
# 解释：机器人开始位于 (0, 0)：
# 1. 向北移动 4 个单位，到达 (0, 4)
# 2. 右转
# 3. 向东移动 1 个单位，然后被位于 (2, 4) 的障碍物阻挡，机器人停在 (1, 4)
# 4. 左转
# 5. 向北走 4 个单位，到达 (1, 8)
# 距离原点最远的是 (1, 8) ，距离为 12 + 82 = 65
class Solution:#https://leetcode.cn/problems/walking-robot-simulation/solution/tu-jie-mo-ni-xing-zou-ji-qi-ren-by-dekeshile/
    def robotSim(self, commands: List[int], obstacles: List[List[int]]) -> int:
        dx = [0, 1, 0, -1]
        dy = [1, 0, -1, 0]
        x = y = di = 0
        obstacleSet = set(map(tuple, obstacles))
        ans = 0
        for cmd in commands:
            if cmd == -2:  #left
                di = (di - 1) % 4
            elif cmd == -1:  #right
                di = (di + 1) % 4
            else:
                for k in range(cmd):
                    if (x+dx[di], y+dy[di]) not in obstacleSet:
                        x += dx[di]
                        y += dy[di]
                        ans = max(ans, x*x + y*y)
        return ans
#1041. 困于环中的机器人
# 在无限的平面上，机器人最初位于 (0, 0) 处，面朝北方。注意:
# 北方向 是y轴的正方向。
# 南方向 是y轴的负方向。
# 东方向 是x轴的正方向。
# 西方向 是x轴的负方向。
# "G"：直走 1 个单位
# "L"：左转 90 度
# "R"：右转 90 度
# 机器人按顺序执行指令 instructions，并一直重复它们。
# 只有在平面中存在环使得机器人永远无法离开时，返回true。否则返回 false。
# 输入：instructions = "GGLLGG"  输出：true
# 解释：机器人最初在(0,0)处，面向北方。
# “G”:移动一步。位置:(0,1)方向:北。
# “G”:移动一步。位置:(0,2).方向:北。
# “L”:逆时针旋转90度。位置:(0,2).方向:西。
# “L”:逆时针旋转90度。位置:(0,2)方向:南。
# “G”:移动一步。位置:(0,1)方向:南。
# “G”:移动一步。位置:(0,0)方向:南。
# 重复，进入循环，返回true:(0,0)—(0,1)—(0,2)—(0,1)—(0,0)。
class Solution:
    def isRobotBounded(self, instructions: str) -> bool:
        dirs = [[1, 0], [0, 1], [-1, 0], [0, -1]]
        d = 0
        x = 0
        y = 0
        for instr in instructions:
            if instr == 'R':
                d = (d + 1) % 4
            elif instr == 'L':
                d = (d + 3) % 4
            elif instr == 'G':
                x += dirs[d][0]
                y += dirs[d][1]
            else:
                assert False, "Unexpected instruction!"
        return (x == 0 and y == 0) or (d != 0)
# 2120. 执行所有后缀指令
# 输入：n = 3, startPos = [0,1], s = "RRDDLU"
# 输出：[1,5,4,3,1,0]
# 解释：机器人从 startPos 出发，并从第 i 条指令开始执行：
# - 0: "RRDDLU" 在移动到网格外之前，只能执行一条 "R" 指令。
# - 1:  "RDDLU" 可以执行全部五条指令，机器人仍在网格内，最终到达 (0, 0) 。
# - 2:   "DDLU" 可以执行全部四条指令，机器人仍在网格内，最终到达 (0, 0) 。
# - 3:    "DLU" 可以执行全部三条指令，机器人仍在网格内，最终到达 (0, 0) 。
# - 4:     "LU" 在移动到网格外之前，只能执行一条 "L" 指令。
# - 5:      "U" 如果向上移动，将会移动到网格外。
# class Solution:
    def executeInstructions(self, n: int, startPos: List[int], s: str) -> List[int]:
        ans = []
        d = {'R':(0,1),'L':(0,-1),'U':(-1,0),'D':(1,0)}
        for i in range(len(s)):
            ops,tmp = s[i:],0
            x,y = startPos[0],startPos[1]#初始坐标
            for op in ops:
                x,y = x+d[op][0],y+d[op][1]
                if 0 <= x < n and 0<= y < n:
                    tmp += 1#未出界+1
                else:
                    break#出界直接停止
            ans.append(tmp)
        return ans
####===================================================================================================================================
#
#
#
#
# 2087. 网格图中机器人回家的最小代价----贪心算法----
# 请你返回机器人回家需要的 最小总代价 。
# 输入：startPos = [1, 0], homePos = [2, 3],
# \     rowCosts = [5, 4, 3], colCosts = [8, 2, 6, 7]
# 输出：18解释：
# 一个最优路径为：从 (1, 0) 开始
# -> 往下走到 (2, 0) 。代价为 rowCosts[2] = 3 。
# -> 往右走到 (2, 1) 。代价为 colCosts[1] = 2 。
# -> 往右走到 (2, 2) 。代价为 colCosts[2] = 6 。
# -> 往右走到 (2, 3) 。代价为 colCosts[3] = 7 。
# 总代价为 3 + 2 + 6 + 7 = 18
class Solution:#----O(m+n)----O(1)----
    def minCost(self, startPos: List[int], homePos: List[int],
                rowCosts: List[int], colCosts: List[int]) -> int:
        r1, c1 = startPos[0], startPos[1]
        r2, c2 = homePos[0], homePos[1]
        res = 0#总代价
        #移动至家所在行，判断行间移动方向并计算对应代价
        if r2 >= r1:
            for i in range(r1 + 1, r2 + 1):
                res += rowCosts[i]
        else:
            for i in range(r2, r1):
                res += rowCosts[i]
        #
        #移动至家所在位置，判断列间移动方向并计算对应代价
        if c2 >= c1:
            for i in range(c1 + 1, c2 + 1):
                res += colCosts[i]
        else:
            for i in range(c2, c1):
                res += colCosts[i]
        return res


# 2017. 网格游戏----两个机器人博弈
# 输入：grid = [[2,5,4],[1,5,1]] 输出：4
# 解释：第一个机器人的最佳路径如红色所示，第二个机器人的最佳路径如蓝色所示。
# 第一个机器人访问过的单元格将会重置为 0 。
# 第二个机器人将会收集到 0 + 0 + 4 + 0 = 4 个点。
#
#题意：如何在第一个机器人🤖走完后，使得第二个机器人🤖路径和最小
# 第一个走完后，只留下矩形的'右上'和'左下'两块区域可以走,可以用前缀和计算
# 右上区域 -> r1[i-1] = r1[i]+grid[0][i]
# 左下区域 -> r2[i+1] = r2[i]+grid[1][i]
# 遍历数组,取min(res,max(r1[i],r2[i]))即可
class Solution:
    def gridGame(self, grid: List[List[int]]) -> int:
        n = len(grid[0])
        r1,r2 = [0]*n,[0]*n
        for i in range(n-1,0,-1):
            r1[i-1] = r1[i]+grid[0][i]
        for i in range(n-1):
            r2[i+1] = r2[i]+grid[1][i]
        res = float('inf')
        for i in range(n):
            res = min(res,max(r1[i],r2[i]))
        return res
class Solution:
    def gridGame(self, grid: List[List[int]]) -> int:
        Col = len(grid[0])
        presum1 = [0 for _ in range(Col + 1)]
        for c in range(Col):
            presum1[c + 1] = presum1[c] + grid[0][c]
        presum2 = [0 for _ in range(Col + 1)]
        for c in range(Col):
            presum2[c + 1] = presum2[c] + grid[1][c]
        res = float('inf')
        for mid in range(Col):
            up = presum1[Col] - presum1[mid+1]
            down = presum2[mid]
            res = min(res, max(up, down))
        return res
####===================================================================================================================================
#
#
#
#
#面试题 08.02. 迷路的机器人
# 设想有个机器人坐在一个网格的左上角，网格 r 行 c 列。机器人只能向下或向右移动，
# 但不能走到一些被禁止的网格（有障碍物）。设计寻找机器人从左上角移动到右下角的路径。
# 网格中的障碍物和空位置分别用 1 和 0 来表示。
# 返回一条可行的路径，路径由经过的网格的行号和列号组成。
# 左上角为 0 行 0 列。如果没有可行的路径，返回空数组。
# 输入:[[0,0,0],
#       [0,1,0],
#       [0,0,0]
# ]输出: [[0,0],[0,1],[0,2],[1,2],[2,2]]
# 输入中标粗的位置即为输出表示的路径，即
# 0行0列（左上角） -> 0行1列 -> 0行2列 -> 1行2列 -> 2行2列（右下角）
class Solution:#----dfs广度----
    def pathWithObstacles(self, obstacleGrid: List[List[int]]) -> List[List[int]]:
        if not obstacleGrid: return []
        row, col = len(obstacleGrid), len(obstacleGrid[0])
        path = []
        def dfs(x, y):
            if x < 0 or x > row - 1 or y < 0 or y > col - 1:
                return False
            if obstacleGrid[x][y] == 1:
                return False
            obstacleGrid[x][y] = 1
            path.append([x, y])##===================================
            if x == row - 1 and y == col - 1:
                return True
            #
            for (dx, dy) in ((x + 1, y), (x, y + 1)):
                if dfs(dx, dy):##===================================
                    return True
            path.pop()##===================================
            return False

        dfs(0, 0)
        return path
class Solution:#----bfs广度----#----bfs广度----##===================================##===================================##===================================##===================================
    def pathWithObstacles(self, obstacleGrid: List[List[int]]) -> List[List[int]]:
        if not obstacleGrid: return []
        row, col = len(obstacleGrid), len(obstacleGrid[0])
        if obstacleGrid[0][0] == 1:
            return []
        #
        path = []#保存路径
        queue = []#保存进行bfs操作的临时状态
        queue.append((0, 0, -1))#0,0表示起点坐标，-1表示入口节点
        while queue:####len(queue) > 0:
            curNode = queue.pop(0)##===================================
            path.append(curNode)
            x, y = curNode[0], curNode[1]
            if x == row-1 and y == col-1:
                return self.print_path(path)##===================================
            for (dx, dy) in ((x+1, y), (x, y+1)):
                if  0 <= dx < row and 0 <= dy < col and obstacleGrid[dx][dy] == 0:
                    queue.append((dx, dy, len(path)-1))    # len(path)-1)表示每个分叉地方的节点
                    obstacleGrid[dx][dy] = 1  # 标记走过
        else:
            return []
    #[(0, 0, -1), (1, 0, 0), (0, 1, 0), (2, 0, 1), (0, 2, 2), (2, 1, 3), (1, 2, 4), (2, 2, 5)]
    def print_path(self, path):
        curNode = path[-1]
        realPath = []
        while curNode[2] != -1:#(2, 2, 5)#(2, 1, 3)#(2, 0, 1)#(1, 0, 0)#(0, 0, -1)
            realPath.append(curNode[0:2])  #坐标
            curNode = path[curNode[2]]   # 下一节点
    # 这里是起点最后才添加进去
        realPath.append(curNode[0:2])#[(2, 2), (2, 1), (2, 0), (1, 0), (0, 0)]
        realPath.reverse()#[(0, 0), (1, 0), (2, 0), (2, 1), (2, 2)]
        return realPath

    class Solution:#----bfs广度----
        def pathWithObstacles(self, obstacleGrid: List[List[int]]) -> List[List[int]]:
            if obstacleGrid[0][0] == 1 or obstacleGrid[-1][-1] == 1:
                return []
            m = len(obstacleGrid)
            n = len(obstacleGrid[0])
            q = deque([(0, 0, [[0, 0]])])##===================================
            seen = set()
            seen.add((0, 0))
            def process(newx, newy):
                if newx <= m - 1 and newy <= n - 1 and obstacleGrid[newx][newy] == 0\
                                                    and (newx, newy) not in seen:
                    seen.add((newx, newy))
                    new_path = path[:]
                    new_path.append([newx, newy])
                    q.append((newx, newy, new_path))
            #
            while q:
                x, y, path = q.popleft()
                if x == m-1 and y==n-1:
                    return path
                # go right
                process(x, y+1)
                # go down
                process(x+1, y)
            return []
haystack = [
  [0,0,0],
  [0,1,0],
  [0,0,0]
]
print(Solution().pathWithObstacles(haystack))#True


#剑指 Offer 13. 机器人的运动范围
# 地上有一个m行n列的方格，从坐标 [0,0] 到坐标 [m-1,n-1] 。
# 一个机器人从坐标 [0, 0] 的格子开始移动，它每次可以向左、右、上、下移动一格（不能移动到方格外），
# 也不能进入行坐标和列坐标的数位之和大于k的格子。
# 例如，当k为18时，机器人能够进入方格 [35, 37] ，因为3+5+3+7=18。但
# 它不能进入方格 [35, 38]，因为3+5+3+8=19。请问该机器人能够到达多少个格子？
# 方法一：深度优先遍历dFS----递归
class Solution:
    def movingCount(self, m: int, n: int, k: int) -> int:
        def dfs(i, j, si, sj):
            if i >= m or j >= n or k < si + sj or (i, j) in visited: return 0
            visited.add((i,j))
            return 1    +dfs(i + 1, j, si + 1 if (i + 1) % 10 else si - 8, sj) \
                         +dfs(i, j + 1, si, sj + 1 if (j + 1) % 10 else sj - 8)
        visited = set()
        return dfs(0, 0, 0, 0)
#方法一：广度优先搜索bfs----队列----bfs通常利用队列实
class Solution:#from queue import Queue
    def movingCount(self, m: int, n: int, k: int) -> int:
        q = []
        q.append((0, 0))
        s = set()
        while q:#not q.empty()##===================================
            x, y = q.pop(0)
            if (x,y) not in s and 0<=x<m and 0<=y<n and digitsum(x)+digitsum(y)<=k:
                s.add((x, y))
                for nx, ny in [(x+1, y), (x, y+1)]:
                    q.append((nx, ny))
        return len(s)#时间复杂度O(mn) 空间复杂度O(mn)
# def sums(x):
#     s = 0
#     while x != 0:
#         s += x % 10
#         x = x // 10
#     return s
def digitsum(n):
    ans = 0
    while n:
        ans += n % 10
        n //= 10
    return ans
class Solution:#----#方法二：递推
    def movingCount(self, m: int, n: int, k: int) -> int:
        vis = set([(0, 0)])
        for i in range(m):
            for j in range(n):
                if ((i-1,j) in vis or (i,j-1) in vis)  \
                        and digitsum(i) + digitsum(j) <= k:
                    vis.add((i, j))
        return len(vis)#时间复杂度O(mn) 空间复杂度O(mn)

####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
#
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
def 回溯算法xxxxxxxxxxxxxxxx__130被围绕的区域__1020飞地的数量__200岛屿数量__1254统计封闭岛屿的数目__463岛屿的周长__695岛屿的最大面积__827最大人工岛msxarea__________():
    pass
#130被围绕的区域
# 给你一个mxn的矩阵board，由若干字符 'X' 和 'O'，
# 找到所有被 'X' 围绕的区域，并将这些区域里所有的 'O' 用 'X' 填充。
# 输入：board = [["X","X","X","X"],["X","O","O","X"],["X","X","O","X"],["X","O","X","X"]]
# 输出：[["X","X","X","X"],["X","X","X","X"],["X","X","X","X"],["X","O","X","X"]]
# 解释：被围绕的区间不会存在于边界上，换句话说，任何边界上的 'O' 都不会被填充为 'X'。
# 任何不在边界上，或不与边界上的 'O' 相连的 'O' 最终都会被填充为 'X'。
# 如果两个元素在水平或垂直方向相邻，则称它们是“相连”的。
# 输入：board = [["X"]]
# 输出：[["X"]]
class Solution:#----DFS深度
    def solve(self, board: List[List[str]]) -> None:
        if not board or not board[0]:
            return
        row = len(board)
        col = len(board[0])
        def dfs(i, j):
            board[i][j] = "B"
            for x, y in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                tmp_i = i + x
                tmp_j = j + y
                if 1 <= tmp_i < row and 1 <= tmp_j < col \
                            and board[tmp_i][tmp_j] == "O":
                    dfs(tmp_i, tmp_j)
        for j in range(col):
            # 第一行
            if board[0][j] == "O":
                dfs(0, j)
            # 最后一行
            if board[row - 1][j] == "O":
                dfs(row-1, j)
        for i in range(row):
            # 第一列
            if board[i][0] == "O":
                dfs(i, 0)
            # 最后一列
            if board[i][col-1] == "O":
                dfs(i, col-1)
        #
        #
        for i in range(row):
            for j in range(col):
                # O 变成 X
                if board[i][j] == "O":
                    board[i][j] = "X"
                # B 变成 O
                if board[i][j] == "B":
                    board[i][j] = "O"
class Solution:#----BFS广度
    def solve(self, board: List[List[str]]) -> None:
        if not board or not board[0]:
            return
        row = len(board)
        col = len(board[0])
        def bfs(i, j):
            queue = []
            queue.append((i, j))
            while queue:
                i, j = queue.pop(0)
                if 0 <= i < row and 0 <= j < col and board[i][j] == "O":
                    board[i][j] = "B"
                    for x, y in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                        queue.append((i + x, j + y))
        for j in range(col):
            # 第一行
            if board[0][j] == "O":
                bfs(0, j)
            # 最后一行
            if board[row - 1][j] == "O":
                bfs(row - 1, j)
        for i in range(row):
            if board[i][0] == "O":
                bfs(i, 0)
            if board[i][col - 1] == "O":
                bfs(i, col - 1)
        #
        for i in range(row):
            for j in range(col):
                if board[i][j] == "O":
                    board[i][j] = "X"
                if board[i][j] == "B":
                    board[i][j] = "O"
#1020飞地的数量
# 给你一个大小为mxn的二进制矩阵grid，其中0表示一个海洋、1表示一个陆地。
# 一次移动是指从一个陆地单元格走到另一个相邻（）的陆地单元格或跨过 grid 的边界。
# 返回网格中 无法 在任意次数的移动中离开网格边界的陆地单元格的数量。
# 输入：grid = [[0,0,0,0],[1,0,1,0],[0,1,1,0],[0,0,0,0]]--输出：3
# 解释：有三个 1 被 0 包围。一个 1 没有被包围，因为它在边界上。
# 输入：grid = [[0,1,1,0],[0,0,1,0],[0,0,1,0],[0,0,0,0]]--输出：0
# 解释：所有 1 都在边界上或可以到达边界。
class Solution:
    def numEnclaves(self, grid: List[List[int]]) -> int:
        def dfs(i, j) -> None:
            if  i < 0 or i >= m or j < 0 or j >= n or \
                grid[i][j] == 0 or vis[i][j]==1:
                return
            vis[i][j] = 1
            for x, y in ((i-1, j), (i+1,j), (i, j-1), (i, j+1)):
                dfs(x, y)
        #
        m = len(grid)
        n = len(grid[0])
        vis = [[0] * n for _ in range(m)]
        for j in range(1, n):
            #第一行
            dfs(0, j)
            #最后一行
            dfs(m-1, j)
        for i in range(m):
            #第一列
            dfs(i, 0)
            #最后一列
            dfs(i, n-1)
        return sum(grid[i][j] and not vis[i][j]
               for i in range(1, m-1) for j in range(1, n-1))





# 200岛屿数量
# 给你一个由 '1'（陆地）和 '0'（水）组成的的二维网格，请你计算网格中岛屿的数量。
# 岛屿总是被水包围，并且每座岛屿只能由水平方向和/或竖直方向上相邻的陆地连接形成。
# 此外，你可以假设该网格的四条边均被水包围。
# 输入：grid = [
#   ["1","1","0","0","0"],
#   ["1","1","0","0","0"],
#   ["0","0","1","0","0"],
#   ["0","0","0","1","1"]
# ]
# 输出：3
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid or not grid[0]:
            return 0
        m, n = len(grid), len(grid[0])
        def dfs(i,j,viewed):##===================================
            if not 0<=i<m or not 0<=j<n or \
                    viewed[i][j]==1 or grid[i][j]=='0':
                return 0##===================================##===================================
            viewed[i][j] = 1
            for a,b in [(0,1),(0,-1),(1,0),(-1,0)]:
                dfs(i+a,j+b,viewed)##===================================
            return 1##===================================##===================================
        #
        #
        viewed = [[0]*len(grid[0]) for _ in range(len(grid))]
        cnt = 0
        for i in range(m):
            for j in range(n):
                cnt += dfs(i, j, viewed)##===================================
        return cnt


                class Solution:#-----dfs---o(mn)----o(mn)----
                    def numIslands(self, grid: List[List[str]]) -> int:
                        if not grid or not grid[0]:
                            return 0
                        def dfs(grid, i, j):  ##===================================
                            # 超过网格范围----#已经是海水了（已经遍历过该节点）
                            # if i < 0 or i >= m or j < 0 or j >= n    or grid[i][j] == '0':
                            if (not 0 <= i < m) or (not 0 <= j < n) or grid[i][j] == '0':
                                return
                            # if grid[i][j] == '0':####grid[i][j]!='1'
                            #     return           ####return
                            # 把当前岛屿淹了 然后对该岛屿的上下左右进行处理（并处理它的邻居）
                            grid[i][j] = '0'  ####2
                            for a, b in [(0, 1), (0, -1), (1, 0), (-1, 0)]:####[(0,-1),(0,1),(-1,0),(1,0)]
                                dfs(grid, i + a, j + b)  ##===================================
                            # dfs(grid,i-1,j)
                            # dfs(grid,i+1,j)
                            # dfs(grid,i,j-1)
                            # dfs(grid,i,j+1)
                        #
                        #
                        cnt = 0
                        m, n = len(grid), len(grid[0])
                        for i in range(m):
                            for j in range(n):
                                if grid[i][j] == '1':
                                    cnt += 1
                                    # 淹没包含这个陆地的整个岛屿
                                    dfs(grid, i, j)
                        return cnt
                class Solution:
                    def numIslands(self, grid: List[List[str]]) -> int:
                        if not grid or not grid[0]:
                            return 0
                        m, n = len(grid), len(grid[0])
                        def dfs(i, j):
                            grid[i][j] = "0"
                            if 0<=i-1<m and grid[i-1][j] == "1":
                                dfs(i-1, j)
                            if 0<=i+1<m and grid[i+1][j] == "1":
                                dfs(i+1, j)
                            if 0<=j-1<n and grid[i][j-1] == "1":
                                dfs(i, j-1)
                            if 0<=j+1<n and grid[i][j+1] == "1":
                                dfs(i, j+1)
                            return
                        #
                        ans = 0
                        for i in range(m):
                            for j in range(n):
                                if grid[i][j] == '1':
                                    ans += 1
                                    dfs(i, j)
                        return ans
                class Solution {
                    public int numIslands(char[][] grid) {
                        int landNum = 0;
                        for(int i = 0; i < grid.length; i++){
                            for(int j = 0; j < grid[0].length; j++){
                                //找到了新岛屿的陆地
                                if(grid[i][j] == '1'){
                                    //岛屿数量+1
                                    landNum++;
                                    //将当前岛屿陆沉（避免下次重复计算）
                                    dfs(grid, i, j);
                                }
                            }
                        }
                        return landNum;
                    }
                    //找到当前岛屿的所有陆地并陆沉
                    public void dfs(char[][] grid, int i, int j){
                        //超出岛屿范围，递归终止
                        if(i < 0 || i >= grid.length || j < 0 || j >= grid[0].length || grid[i][j] != '1'){
                            return;
                        }
                        //陆沉（也可标记为0）
                        grid[i][j] = '2';
                        //深度优先遍历
                        dfs(grid, i - 1, j);
                        dfs(grid, i + 1, j);
                        dfs(grid, i, j - 1);
                        dfs(grid, i, j + 1);
                    }
                }
#1254统计封闭岛屿的数目##===================================
# 二维矩阵grid由0土地和 1水组成。岛是由最大的4个方向连通的0组成的群，
# 封闭岛是一个 完全 由1包围（左、上、右、下）的岛。
# 请返回 封闭岛屿 的数目。
# 输入：grid = [[1,1,1,1,1,1,1,0],[1,0,0,0,0,1,1,0],[1,0,1,0,1,1,1,0],[1,0,0,0,0,1,0,1],[1,1,1,1,1,1,1,0]]
# 输出：2
# 解释：灰色区域是封闭岛屿，因为这座岛屿完全被水域包围（即被1区域包围）
class Solution:#----dfs深度----
    def closedIsland(self, grid: List[List[int]]) -> int:
        def dfs(grid, i, j):
            if (not 0 <= i < m) or (not 0 <= j < n):
                self.tag = 0
                return
            if grid[i][j] == 1:
                return
            grid[i][j] = 1
            for a, b in [(0, 1), (0, -1), (1, 0), (-1, 0)]:  ####[(0,-1),(0,1),(-1,0),(1,0)]
                dfs(grid, i + a, j + b)  ##===================================
        #             # dfs(grid,i-1,j)
        #             # dfs(grid,i+1,j)
        #             # dfs(grid,i,j-1)
        #             # dfs(grid,i,j+1)
        # grid[x][y] = 1
        # for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        #     nx, ny = x+dx, y+dy
        #     if 0 <= nx < m and 0 <= ny < n:
        #         if grid[nx][ny] == 0:
        #             dfs(grid, nx, ny)
        #     else:
        #         self.tag = 0
        #
        #
        if not grid or not grid[0]:
            return 0
        m, n = len(grid), len(grid[0])
        res = 0
        tag = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    self.tag = 1
                    dfs(grid, i, j)
                    res += self.tag
        return res
        class Solution {
            private int val;
            public int closedIsland(int[][] grid) {
                int closedLandNum = 0;
                for(int i = 0; i < grid.length; i++){
                    for(int j = 0; j < grid[0].length; j++){
                        if(grid[i][j] == 0){
                            val = 1;
                            dfs(grid, i, j);
                            closedLandNum += val;
                        }
                    }
                }
                return closedLandNum;
            }
            public void dfs(int[][] grid, int i, int j){
                if(i < 0 || i == grid.length || j < 0 || j == grid[0].length){
                    val = 0;
                    return;
                }
                if(grid[i][j] != 0)
                 return;
                grid[i][j] = 1;
                dfs(grid, i - 1, j);
                dfs(grid, i + 1, j);
                dfs(grid, i, j - 1);
                dfs(grid, i, j + 1);
            }
        }
####===================================================================================================================================
# 463岛屿的周长----简单----695岛屿的最大面积 827最大人工岛msarea
# #输入：grid = [[0,1,0,0],[1,1,1,0],[0,1,0,0],[1,1,0,0]]输出：16
# 解释：它的周长是上面图片中的 16 个黄色的边
# 输入：grid = [[1]]输出：4
# 输入：grid = [[1,0]]输出：4
# 著作权归领扣网络所有。商业转载请联系官方授权，非商业转载请注明出处。
# 观察发现所谓的周长其实是由陆地与水以及陆地与边界的相交线
# 因此对于陆地的格子查看其上下左右四周是否为水域或者边界
# 是水域或者边界则对陆地的周长贡献加一然后遍历所有格子可得答案
class Solution:  # ----O(mn)----O(1)
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        ans = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j]:
                    if (i + 1 < m and not grid[i + 1][j]) or i == m - 1:
                        ans += 1
                    if (i - 1 >= 0 and not grid[i - 1][j]) or i == 0:
                        ans += 1
                    if (j + 1 < n and not grid[i][j + 1]) or j == n - 1:
                        ans += 1
                    if (j - 1 >= 0 and not grid[i][j - 1]) or j == 0:
                        ans += 1
        return ans
class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        C = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    C += 4
                    if i - 1 >= 0 and grid[i - 1][j] == 1:
                        C -= 1
                    if i + 1 < m and grid[i + 1][j] == 1:
                        C -= 1
                    if j - 1 >= 0 and grid[i][j - 1] == 1:
                        C -= 1
                    if j + 1 < n and grid[i][j + 1] == 1:
                        C -= 1
        return C
####===================================================================================================================================
#695岛屿的最大面积
# 给你一个大小为 m x n 的二进制矩阵 grid 。
# 岛屿是由一些相邻的1(代表土地) 构成的组合，这里的「相邻」要求两个1必须在 水平或者竖直的四个方向上 相邻。
# 你可以假设 grid 的四个边缘都被 0（代表水）包围着。
# 岛屿的面积是岛上值为 1 的单元格的数目。
# 计算并返回 grid 中最大的岛屿面积。如果没有岛屿，则返回面积为 0 。
class Solution:#-----dfs---o(mn)----o(mn)----
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        if not grid or not grid[0]:
            return 0
        m, n = len(grid), len(grid[0])
        def dfs(grid, i, j):  ##===================================
            # if i < 0 or i >= m or j < 0 or j >= n    or grid[i][j] == 0:
            if (not 0 <= i < len(grid)) or (not 0 <= j < len(grid[0])) or grid[i][j] != 1:
                return 0
            # if grid[i][j] == '0':####grid[i][j]!='1'
            #     return           ####return
            grid[i][j] = 2       ####2
            area = 1
            for a, b in [(0, 1), (0, -1), (1, 0), (-1, 0)]:  ####[(0,-1),(0,1),(-1,0),(1,0)]
                area +=  dfs(grid, i+a, j+b)##===================================
            # dfs(grid,i-1,j)
            # dfs(grid,i+1,j)
            # dfs(grid,i,j-1)
            # dfs(grid,i,j+1)
            return area
        #
        #
        maxArea = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 1:##===================================
                    # 淹没包含这个陆地的整个岛屿
                    maxArea = max(maxArea, dfs(grid, i, j))
        return maxArea
class Solution:#-----dfs深度+栈---o(mn)----o(mn)----
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ans = 0
        for i, l in enumerate(grid):
            for j, n in enumerate(l):
                if grid[i][j] != 1:##===================================
                    continue
                cur = 0
                stack = [(i, j)]
                while stack:
                    cur_i, cur_j = stack.pop()
                    if cur_i < 0 or cur_j < 0 or \
                       cur_i == len(grid) or cur_j == len(grid[0]) \
                       or grid[cur_i][cur_j] != 1:##===================================
                        continue
                    cur += 1
                    grid[cur_i][cur_j] = 0
                    for di, dj in [[0, 1], [0, -1], [1, 0], [-1, 0]]:
                        stack.append((cur_i + di, cur_j + dj))
                ans = max(ans, cur)
        return ans
#
class Solution:#----bfs广度优先搜索+队列---o(mn)----o(mn)----
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ans = 0
        for i, l in enumerate(grid):
            for j, n in enumerate(l):
                if grid[i][j] != 1:##===================================
                    continue
                cur = 0
                q = collections.deque([(i, j)])
                while q:
                    cur_i, cur_j = q.popleft()
                    if cur_i < 0 or cur_j < 0 or\
                            cur_i == len(grid) or cur_j == len(grid[0]) \
                            or grid[cur_i][cur_j] != 1:##===================================
                        continue
                    cur += 1
                    grid[cur_i][cur_j] = 0
                    for di, dj in [[0, 1], [0, -1], [1, 0], [-1, 0]]:
                        q.append((cur_i + di, cur_j + dj))
                ans = max(ans, cur)
        return ans
####
####
827最大人工岛
给你一个大小为 n x n 二进制矩阵 grid 。最多 只能将一格 0 变成 1 。
返回执行此操作后，grid 中最大的岛屿面积是多少？
岛屿 由一组上、下、左、右四个方向相连的 1 形成。
输入: grid = [[1, 0], [0, 1]]
输出: 3
解释: 将一格0变成1，最终连通两个小岛得到面积为 3 的岛屿。
输入: grid = [[1, 1], [1, 0]]
输出: 4
解释: 将一格0变成1，岛屿的面积扩大为 4。
输入: grid = [[1, 1], [1, 1]]
输出: 4
解释: 没有0可以让我们变成1，面积依然为 4。
#思路
class Solution:
    def largestIsland(self, grid: List[List[int]]) -> int:
        visited = set()  # 标记访问过的位置
        m, n = len(grid), len(grid[0])
        res = 0
        island_size = 0  # 用于保存当前岛屿的尺寸
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]  # 四个方向
        islands_size = defaultdict(int)  # 保存每个岛屿的尺寸

        def dfs(island_num, r, c):
            visited.add((r, c))
            grid[r][c] = island_num  # 访问过的位置标记为岛屿编号
            nonlocal island_size
            island_size += 1
            for i in range(4):
                nextR = r + directions[i][0]
                nextC = c + directions[i][1]
                if (nextR not in range(m) or  # 行坐标越界
                        nextC not in range(n) or  # 列坐标越界
                        (nextR, nextC) in visited):  # 坐标已访问
                    continue
                if grid[nextR][nextC] == 1:  # 遇到有效坐标，进入下一个层搜索
                    dfs(island_num, nextR, nextC)

        island_num = 2  # 初始岛屿编号设为2， 因为grid里的数据有0和1， 所以从2开始编号
        all_land = True  # 标记是否整个地图都是陆地
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 0:
                    all_land = False  # 地图里不全是陆地
                if (r, c) not in visited and grid[r][c] == 1:
                    island_size = 0  # 遍历每个位置前重置岛屿尺寸为0
                    dfs(island_num, r, c)
                    islands_size[island_num] = island_size  # 保存当前岛屿尺寸
                    island_num += 1  # 下一个岛屿编号加一
        if all_land:
            return m * n  # 如果全是陆地， 返回地图面积

        count = 0  # 某个位置0变成1后当前岛屿尺寸
        # 因为后续计算岛屿面积要往四个方向遍历，但某2个或3个方向的位置可能同属于一个岛，
        # 所以为避免重复累加，把已经访问过的岛屿编号加入到这个集合
        visited_island = set()  # 保存访问过的岛屿
        for r in range(m):
            for c in range(n):
                if grid[r][c] == 0:
                    count = 1  # 把由0转换为1的位置计算到面积里
                    visited_island.clear()  # 遍历每个位置前清空集合
                    for i in range(4):
                        nearR = r + directions[i][0]
                        nearC = c + directions[i][1]
                        if nearR not in range(m) or nearC not in range(n):  # 周围位置越界
                            continue
                        if grid[nearR][nearC] in visited_island:  # 岛屿已访问
                            continue
                        count += islands_size[grid[nearR][nearC]]  # 累加连在一起的岛屿面积
                        visited_island.add(grid[nearR][nearC])  # 标记当前岛屿已访问
                    res = max(res, count)
        return res
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================

def 回溯算法xxxxxxxxxxxxxxxx____回溯模板____79单词搜索__BM61矩阵最长递增路径____207课程表__399除法求值():
    pass
# def 递归函数(*位置索引):====回溯模板
#     if 不满足条件：索引超出矩阵范围，不满足题目条件，已经遍历过等
#     	return False
#     if 满足最终条件:
#         return True
#     visited[i][j] = 1
#     for 所有方向：
#     	if 递归函数==True:
#             return True
#     # 遍历结束没有return True说明全是False，也就是该位置没有满足条件的
#     visited[i][j] = 0 # 回溯的核心，释放visited
#     return False
# 79. 单词搜索
# 给定一个 m x n 二维字符网格 board 和一个字符串单词 word 。
# 如果 word 存在于网格中，返回 true ；否则，返回 false 。
# 单词必须按照字母顺序，通过相邻的单元格内的字母构成，
# 其中“相邻”单元格是那些水平相邻或垂直相邻的单元格。
# 同一个单元格内的字母不允许被重复使用。
# [ ['A','B','C','E'],
#   ['S','F','C','S'],
#   ['A','D','E','E']]
# 给定 word = "ABCCED", 返回 true
# 给定 word = "SEE", 返回 true
# 给定 word = "ABCB", 返回 false
class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m = len(board)
        n = len(board[0])
        viewed = [[0]*n for _ in range(m)]
        def dfs(i,j,k,viewed):##===================================
            if not 0<=i<m or not 0<=j<n or not 0<=k<len(word) \
                    or viewed[i][j]==1 or board[i][j]!=word[k]:
                return False
            if k == len(word)-1:
                return True
            viewed[i][j] = 1
            for a,b in [(1,0),(-1,0),(0,1),(0,-1)]:
                if dfs(i+a,j+b,k+1,viewed):##===================================
                    return True
            viewed[i][j] = 0
            return False
        #
        #
        for i in range(m):
            for j in range(n):
               if dfs(i,j,0,viewed):##===================================
                   return True
        return False




# ## BM61 矩阵最长递增路径
# 给定一个 n 行 m 列矩阵 matrix ，矩阵内所有数均为非负整数。 你需要在矩阵中找到一条最长路径，使这条路径上的元素是递增的。并输出这条最长路径的长度。
# 这个路径必须满足以下条件：
# 1. 对于每个单元格，你可以往上，下，左，右四个方向移动。 你不能在对角线方向上移动或移动到边界外。
# 2. 你不能走重复的单元格。即每个格子最多只能走一次。
class Solution:
    global dirs
    # 记录四个方向
    dirs = [[-1, 0], [1, 0], [0, -1], [0, 1]]
    global n, m
    # 深度优先搜索，返回最大单元格数
    def dfs(self, matrix: List[List[int]], dp: List[List[int]], i: int, j: int):
        if dp[i][j] != 0:
            return dp[i][j]
        dp[i][j] += 1
        for k in range(4):
            nexti = i + dirs[k][0]
            nextj = j + dirs[k][1]
            # 判断条件
            if nexti >= 0 and nexti < n and nextj >= 0 and nextj < m and matrix[nexti][nextj] > matrix[i][j]:
                dp[i][j] = max(dp[i][j], self.dfs(matrix, dp, nexti, nextj) + 1)##===================================
        return dp[i][j]

    def solve(self, matrix: List[List[int]]) -> int:
        global n, m
        # 矩阵不为空
        if len(matrix) == 0 or len(matrix[0]) == 0:
            return 0
        res = 0
        n = len(matrix)
        m = len(matrix[0])
        # i，j处的单元格拥有的最长递增路径
        dp = [[0 for col in range(m)] for row in range(n)]
        for i in range(n):
            for j in range(m):
                # 更新最大值
                res = max(res, self.dfs(matrix, dp, i, j))##===================================
        return res


# #207课程表
# 你这个学期必须选修 numCourses 门课程，记为 0 到 numCourses - 1 。
# 在选修某些课程之前需要一些先修课程。 先修课程按数组 prerequisites 给出，
# 其中 prerequisites[i] = [ai, bi] ，表示如果要学习课程 ai 则 必须 先学习课程  bi 。
# 例如，先修课程对 [0, 1] 表示：想要学习课程 0 ，你需要先完成课程 1 。
# 请你判断是否可能完成所有课程的学习？如果可以，返回 true ；否则，返回 false 。
# 示例 1：
# 输入：numCourses = 2, prerequisites = [[1,0]]
# 输出：true
# 解释：总共有 2 门课程。学习课程 1 之前，你需要完成课程 0 。这是可能的。
# 示例 2：
# 输入：numCourses = 2, prerequisites = [[1,0],[0,1]]
# 输出：false
# 解释：总共有 2 门课程。学习课程 1 之前，你需要先完成​课程 0 ；并且学习课程 0 之前，你还应先完成课程 1 。这是不可能的。
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        edges = collections.defaultdict(list)
        visited = [0] * numCourses
        result = list()
        valid = True
        for info in prerequisites:
            edges[info[1]].append(info[0])
        ####
        def dfs(u: int):
            nonlocal valid
            visited[u] = 1
            for v in edges[u]:
                if visited[v] == 0:
                    dfs(v)
                    if not valid:
                        return
                elif visited[v] == 1:
                    valid = False
                    return
            visited[u] = 2
            result.append(u)
        for i in range(numCourses):
            if valid and not visited[i]:
                dfs(i)
        return valid
# 399除法求值
# 输入：equations = [["a","b"],["b","c"]], values = [2.0,3.0],
# queries = [["a","c"],["b","a"],["a","e"],["a","a"],["x","x"]]
# 输出：[6.00000,0.50000,-1.00000,1.00000,-1.00000]
# 解释：
# 条件：a / b = 2.0, b / c = 3.0
# 问题：a / c = ?, b / a = ?, a / e = ?, a / a = ?, x / x = ?
# 结果：[6.0, 0.5, -1.0, 1.0, -1.0 ]
# 注意：x 是未定义的 => -1.0
class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        graph = defaultdict(list)
        for (a, b), val in zip(equations, values):
            graph[a].append((b, val))
            graph[b].append((a, 1.0 / val))

        def bfs(init, goal):
            if init not in graph or goal not in graph:
                return -1.0
            explored = {init}
            q = deque([(init, 1.0)])
            while q:
                node, v = q.popleft()
                if node == goal:
                    return v
                for nxt, cost in graph[node]:
                    if nxt not in explored:
                        explored.add(nxt)
                        q.append((nxt, v * cost))
            return -1.0
        return [bfs(i, g) for i, g in queries]




# LCP 22. 黑白方格画====排列组合##===================================##===================================##===================================##===================================
# https://leetcode.cn/problems/ccw6C7/solution/shu-xue-tui-dao-by-sunrise-z/
# 小扣希望最终的成品上需要有 k 个黑色格子，请返回小扣共有多少种涂色方案。
# 注意：两个方案中任意一个相同位置的格子颜色不同，就视为不同的方案。
class Solution:
    def paintingPlan(self, n: int, k: int) -> int:
        if k in (0,n*n):#if k == 0 or k==n*n:
            return 1
        def get(n,a):
            #计算组合公式迭代版
            res = 1
            for i in range(n,n-a,-1):
                res*=i
            for j in range(1,a+1):
                res/=j
            return res
        ans=0
        for i in range(n):
            for j in range(n):
                if n*(i+j)-(i*j) ==k:
                    ans+=get(n,i)*get(n,j)
        return int(ans)
        # class Solution:
        #     def paintingPlan(self, n: int, k: int) -> int:
        #         if k in (0,n*n):return 1
        #         def get(n,a):
        #             #计算组合公式递归版
        #             def helper(n):
        #                 if n<=1:return 1
        #                 return  n*helper(n-1)
        #             return helper(n)/(helper(a)*helper(n-a))
        #         ans=0
        #         for i in range(n):
        #             for j in range(n):
        #                 if n*(i+j)-(i*j) ==k:
        #                     ans+=get(n,i)*get(n,j)
        #         return int(ans)


def 回溯算法xxxxxxxxxxxxxxxx_____腐烂的橘子_2d栈__289生命游戏____():
    pass
994腐烂的橘子_2d栈
# 但是类似 【994腐烂的橘子】
# 题目内容
# 在给定的 m x n 网格 grid 中，每个单元格可以有以下三个值之一：
# 值 0 代表空单元格；
# 值 1 代表新鲜橘子；
# 值 2 代表腐烂的橘子。
# 每分钟，腐烂的橘子 周围 4 个方向上相邻 的新鲜橘子都会腐烂。
# 返回 直到单元格中没有新鲜橘子为止所必须经过的最小分钟数。如果不可能，返回 -1 。
class Solution:##----队列(先进先出)
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        queue = []##collections.deque()
        for r, row in enumerate(grid):
            for c, val in enumerate(row):
                if val == 2:
                    queue.append((r, c, 0))
        ####
        def neighbors(r, c) -> (int, int):
            for nr, nc in ((r - 1, c), (r, c - 1), (r + 1, c), (r, c + 1)):
                # 边界约束
                if 0 <= nr < rows and 0 <= nc < cols:
                    yield nr, nc
        round = 0
        while queue:
            r, c, round = queue.pop(0)##queue.popleft()
            for nr, nc in neighbors(r, c):
                if grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    queue.append((nr, nc, round + 1))
        if any(1 in row for row in grid):
            return -1
        return round


289生命游戏
如果活细胞周围八个位置的活细胞数少于两个，则该位置活细胞死亡；
如果活细胞周围八个位置有两个或三个活细胞，则该位置活细胞仍然存活；
如果活细胞周围八个位置有超过三个活细胞，则该位置活细胞死亡；
如果死细胞周围正好有三个活细胞，则该位置死细胞复活；
输入：board = [[0,1,0],[0,0,1],[1,1,1],[0,0,0]]
输出：[[0,0,0],[1,0,1],[0,1,1],[0,1,0]]
输入：board = [[1,1],[1,0]]
输出：[[1,1],[1,1]]
class Solution:
    def gameOfLife(self, board: List[List[int]]) -> None:
        neighbors = [(1,0), (1,-1), (0,-1), (-1,-1), (-1,0), (-1,1), (0,1), (1,1)]
        rows = len(board)
        cols = len(board[0])
        # 从原数组复制一份到 copy_board 中
        copy_board = [[board[row][col] for col in range(cols)] for row in range(rows)]
        # 遍历面板每一个格子里的细胞
        for row in range(rows):
            for col in range(cols):
                # 对于每一个细胞统计其八个相邻位置里的活细胞数量
                live_neighbors = 0
                for neighbor in neighbors:

                    r = (row + neighbor[0])
                    c = (col + neighbor[1])

                    # 查看相邻的细胞是否是活细胞
                    if (r < rows and r >= 0) and (c < cols and c >= 0) and (copy_board[r][c] == 1):
                        live_neighbors += 1

                # 规则 1 或规则 3
                if copy_board[row][col] == 1 and (live_neighbors < 2 or live_neighbors > 3):
                    board[row][col] = 0
                # 规则 4
                if copy_board[row][col] == 0 and live_neighbors == 3:
                    board[row][col] = 1






