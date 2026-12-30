from typing import List
import collections.deque
import sys
#155. 最小栈
# 设计一个支持 push ，pop ，top 操作，并能在常数时间内检索到最小元素的栈。
# 实现 MinStack 类:
# MinStack() 初始化堆栈对象。
# void push(int val) 将元素val推入堆栈。
# void pop() 删除堆栈顶部的元素。
# int top() 获取堆栈顶部的元素。
# int getMin() 获取堆栈中的最小元素。
# 输入：
# ["MinStack","push","push","push","getMin","pop","top","getMin"]
# [[],[-2],[0],[-3],[],[],[],[]]
# 输出：[null,null,null,null,-3,null,0,-2]
# 解释：
# MinStack minStack = new MinStack();
# minStack.push(-2);
# minStack.push(0);
# minStack.push(-3);
# minStack.getMin();   --> 返回 -3.
# minStack.pop();
# minStack.top();      --> 返回 0.
# minStack.getMin();   --> 返回 -2.
class Solution:
    def __init__(self):
        self.s1 = []
        self.s2 = []
    def push(self, node):
        self.s1.append(node)
        #空或者新元素较小，则入栈
        if len(self.s2) == 0 or self.s2[-1] > node:
            self.s2.append(node)
        else:
            #重复加入栈顶
            self.s2.append(self.s2[-1])
    def pop(self):
        self.s1.pop()
        self.s2.pop()
    def top(self):
        return self.s1[-1]
    def min(self):
        return self.s2[-1]
                # class Solution:
                #     def __init__(self):
                #         self.stack = []
                #         self.min_stack = []
                #     def push(self, x: int) -> None:
                #         self.stack.append(x)
                #         if len(self.min_stack)==0 or self.min_stack[-1]>x:
                #             self.min_stack.append(x)
                #         else:
                #             self.min_stack.append(self.min_stack[-1])
                #
                #     def pop(self) -> None:
                #         self.stack.pop()
                #         self.min_stack.pop()
                #
                #     def top(self) -> int:
                #         return self.stack[-1]
                #
                #     def getMin(self) -> int:
                #         return self.min_stack[-1]
# class MinStack:
#     def __init__(self):
#         self.stack = []
#         self.min_stack = [math.inf]
#     def push(self, x: int) -> None:
#         self.stack.append(x)
#         self.min_stack.append(min(x, self.min_stack[-1]))
#
#     def pop(self) -> None:
#         self.stack.pop()
#         self.min_stack.pop()
#
#     def top(self) -> int:
#         return self.stack[-1]
#
#     def getMin(self) -> int:
#         return self.min_stack[-1]





# 394. 字符串解码----栈
# 给定一个经过编码的字符串，返回它解码后的字符串。
# 编码规则为: k[encoded_string]，正好重复k次。注意k保证为正整数
# 输入字符串中没有额外的空格，且输入的方括号总是符合格式要求的。
# 所有的数字只表示重复的次数 k ，例如不会出现像 3a 或 2[4] 的输入
# 示例 1：输入：s = "3[a]2[bc]"输出："aaabcbc"
# 示例 2：输入：s = "3[a2[c]]"输出："accaccacc"
# 示例 3：输入：s = "2[abc]3[cd]ef"输出："abcabccdcdcdef"
# 示例 4：输入：s = "abc3[cd]xyz"输出："abccdcdcdxyz"
#解法一：辅助栈法
class Solution:
    def decodeString(self, s: str) -> str:####"32[a]2[bc]"
        stack = []
        res, multi = "", 0
        for c in s:
            if c == '[':
                stack.append([multi, res])
                res, multi = "", 0
            elif c == ']':
                cur_multi, last_res = stack.pop()
                res = last_res + cur_multi * res
            elif '0' <= c <= '9':
                multi = multi * 10 + int(c)
            else:
                res += c
        return res#时间复杂度O(N),空间复杂度O(N)
s = "32[a]2[bc]"
res = Solution().decodeString(s)
print(res)#aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaabcbc
#71. 简化路径
# 给你一个字符串path，表示指向某一文件或目录的Unix风格绝对路径
# （以 '/' 开头），请你将其转化为更加简洁的规范路径。
# #
# 始终以斜杠 '/' 开头。
# 两个目录名之间必须只有一个斜杠 '/' 。
# 最后一个目录名（如果存在）不能 以 '/' 结尾。
# 此外，路径仅包含从根目录到目录的路径上的目录（不含 '.' 或 '..'）
# 返回简化后得到的 规范路径 。
# 输入：path = "/home/"输出："/home"
# 解释：注意，最后一个目录名后面没有斜杠。
# 输入：path = "/../"输出："/"
# 解释：从根目录向上一级是不可行的，因为根目录是你可以到达的最高级
# 输入：path = "/home//foo/"输出："/home/foo"
# 解释：在规范路径中，多个连续斜杠需要用一个斜杠替换。
class Solution:
    def simplifyPath(self, path: str) -> str:
        names = path.split("/")
        stack = list()
        for name in names:
            if name == "..":
                if stack:
                    stack.pop()
            elif name and name != ".":
                stack.append(name)
        return "/" + "/".join(stack)












def __3xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx__逆波兰表达式求值__基本计算器__基本计算器II__():
    pass
# 150. 逆波兰表达式求值
class Solution:
    def evalRPN(self, tokens) -> int:
        op_to_binary_fn = {
            "+": add,
            "-": sub,
            "*": mul,
            "/": lambda x, y: int(x / y),  # 需要注意 python 中负数除法的表现与题目不一致
        }
        stack = []
        for item in tokens:
            if item not in {"+", "-", "*", "/"}:
                stack.append(item)
            else:
                first_num = stack.pop()
                second_num = stack.pop()##===================================
                stack.append(int(op_to_binary_fn[item](first_num, second_num)))
                # stack.append(int(eval(f'{second_num} {item} {first_num}')))#第一个出来的在运算符后面
        return int(stack.pop()) # 如果一开始只有一个数，那么会是字符串形式的
class Solution:
    def evalRPN(self, tokens) -> int:
        op_to_binary_fn = {
            "+": add,
            "-": sub,
            "*": mul,
            "/": lambda x, y: int(x / y),  # 需要注意 python 中负数除法的表现与题目不一致
        }
        stack = []
        for item in tokens:
            if item not in {"+", "-", "*", "/"}:
                # stack.append(item)
                stack.append(int(item))##===================================
            else:
                second_num = stack.pop()
                first_num = stack.pop()
                stack.append(op_to_binary_fn[item](first_num, second_num))
                # stack.append(int(eval(f'{second_num} {item} {first_num}')))#第一个出来的在运算符后面
        return int(stack.pop()) ####stack[0]# 如果一开始只有一个数，那么会是字符串形式的
            # class Solution:
            #     def evalRPN(self, tokens: List[str]) -> int:
            #         op_to_binary_fn = {
            #             "+": add,
            #             "-": sub,
            #             "*": mul,
            #             "/": lambda x, y: int(x / y),  # 需要注意 python 中负数除法的表现与题目不一致
            #         }
            #         stack = list()
            #         for token in tokens:
            #             try:
            #                 num = int(token)
            #             except ValueError:
            #                 num2 = stack.pop()
            #                 num1 = stack.pop()
            #                 num = op_to_binary_fn[token](num1, num2)
            #             finally:
            #                 stack.append(num)
            #         return stack[0]
#224. 基本计算器
# 给你一个字符串表达式 s ，请你实现一个基本计算器来计算并返回它的值。
# 注意:不允许使用任何将字符串作为数学表达式计算的内置函数，比如 eval() 。
# 输入：s = "1 + 1"输出：2示例 2：
# 输入：s = " 2-1 + 2 "输出：3示例 3：
# 输入：s = "(1+(4+5+2)-3)+(6+8)"输出：23
class Solution:
    def calculate(self, s: str) -> int:
        ops = [1]
        sign = 1

        ret = 0
        n = len(s)
        i = 0
        while i < n:
            if s[i] == ' ':
                i += 1
            elif s[i] == '+':
                sign = ops[-1]
                i += 1
            elif s[i] == '-':
                sign = -ops[-1]
                i += 1
            elif s[i] == '(':
                ops.append(sign)
                i += 1
            elif s[i] == ')':
                ops.pop()
                i += 1
            else:
                num = 0
                while i < n and s[i].isdigit():
                    num = num * 10 + ord(s[i]) - ord('0')
                    i += 1
                ret += num * sign
        return ret
#227. 基本计算器 II
# 字符串表达式s ，实现一个基本计算器来计算并返回它的值。
# 整数除法仅保留整数部分。
# 表达式总是有效的。所有中间结果将在 [-231, 231 - 1] 范围内。
# 注意：不允许使用将字符串作为数学表达式的内置函数，比如 eval() 。
# 示例 1：输入：s = "3+2*2"输出：7
# 示例 2：输入：s = " 3/2 "输出：1
# 示例 3：输入：s = " 3+5 / 2 "输出：5
class Solution:
    def calculate(self, s: str) -> int:
        n = len(s)
        stack = []
        preSign = '+'
        num = 0
        for i in range(n):
            if s[i] != ' ' and s[i].isdigit():
                num = num * 10 + ord(s[i]) - ord('0')
            print(num)#"3+2*2"==3--3--2--2--2
            if i == n - 1 or s[i] in '+-*/':
                if preSign == '+':
                    stack.append(num)
                elif preSign == '-':
                    stack.append(-num)
                elif preSign == '*':
                    stack.append(stack.pop() * num)
                else:
                    stack.append(int(stack.pop() / num))
                preSign = s[i]
                num = 0
        return sum(stack)




def __1xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx__有效的括号__最长有效括号__删除无效的括号最小__():
    pass
# 20. 有效的括号
class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for item in s:
            if item == '(':
                stack.append(')')
            elif item == '[':
                stack.append(']')
            elif item == '{':
                stack.append('}')
            elif stack and stack[-1] == item:##===================================
                stack.pop()##===================================
            else:
                return False
        return True if not stack    else False##===================================
def isvalid(s):
    stack = []
    for item in s:
        if item == '{':
            if ']' in stack or ')' in stack:
                return False
            stack.append('}')
        elif item == '[':
            if ')' in stack:
                return False
            stack.append(']')
        elif item == '(':
            stack.append(')')
        elif stack and stack[-1] == item:
            stack.pop()
        else:
            return False
    return True if not stack else False
s = "({})"
print(isvalid(s))
#
#
#32. 最长有效括号
# '(' 和 ')' ，找出最长有效（格式正确且连续）括号子串的长度。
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
class Solution:#----动态dp
    def longestValidParentheses(self, s: str) -> int:
        n = len(s)
        if n == 0: return 0
        dp = [0] * n
        res = 0
        for i in range(n):
            if i>0 and s[i] == ")":
                if  s[i - 1] == "(":
                    dp[i] = dp[i - 2] + 2
                elif s[i - 1] == ")" and i - dp[i - 1] - 1 >= 0\
                                     and s[i - dp[i-1] - 1] == "(":
                    dp[i] = dp[i - 1] + 2 + dp[i - dp[i - 1] - 2]
                if dp[i] > res:
                    res = dp[i]
        return res
s = "(()"
res = Solution().longestValidParentheses(s)
print(res)#2

# 301. 删除无效的括号-最小
#给你一个由若干括号和字母组成的字符串 s ，删除最小数量的无效括号，使得输入的字符串有效。
# 返回所有可能的结果。答案可以按 任意顺序 返回。
# 输入：s = "()())()"输出：["(())()","()()()"]
# 输入：s = "(a)())()"输出：["(a())()","(a)()()"]
# 输入：s = ")("输出：[""]
class Solution:
    def removeInvalidParentheses(self, s: str) -> List[str]:
         def isValid(s:str)->bool:
             cnt = 0
             for c in s:
                 if c == "(": cnt += 1
                 elif c == ")": cnt -= 1
                 if cnt < 0:#只用中途cnt出现了负值，要终止循环-已经出现非法字符了
                     return False
             return cnt == 0
        #
         level = {s}
         while level:
             valid = [s for s in level if isValid(s)]
             if valid:
                 return valid
             next_level = []#下一层level
             for v in level:
                 for i in range(len(v)):
                     if v[i] in ["(",")"]:#得到删掉每一个括号字符的所有可能
                         next_level.append(v[:i]+v[i+1:])
             level = set(next_level)
         return []




def __2xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx__比较含退格的字符串__删除字符串中的所有相邻重复项____长按键入__994腐烂的橘子_2d栈__():
    pass
# 844.比较含退格的字符串
# 给定 s 和 t 两个字符串，当它们分别被输入到空白的文本编辑器后，如果两者相等，返回 true 。# 代表退格字符。
# 注意：如果对空文本输入退格字符，文本继续为空。
# 输入：s = "ab#c", t = "ad#c"输出：true解释：s 和 t 都会变成 "ac"。
####时间复杂度：O(n + m)
####空间复杂度：O(n + m)
class Solution:
    def get_string(self, s: str) -> str :
        bz = []
        for i in range(len(s)) :
            c = s[i]
            if c != '#' :
                bz.append(c) # 模拟入栈
            elif bz:#栈非空才能弹栈
                bz.pop()#模拟弹栈
        return str(bz)
    def backspaceCompare(self, s: str, t: str) -> bool:
        return self.get_string(s) == self.get_string(t)
        pass
# 优化方法（从后向前双指针）O(1) 空间复杂度##===================================
# 同时从后向前遍历S和T（i初始为S末尾，j初始为T末尾），记录#的数量，模拟消除的操作，
# # 如果#用完了，就开始比较S[i]和S[j]。
# 时间复杂度：O(n + m)
# 空间复杂度：O(1)
# class Solution:
#     def backspaceCompare(self, s: str, t: str) -> bool:
#         s_index, t_index = len(s) - 1, len(t) - 1
#         s_backspace, t_backspace = 0, 0 # 记录s,t的#数量
#         while s_index >= 0 or t_index >= 0: # 使用or，以防长度不一致
#             while s_index >= 0: # 从后向前，消除s的#
#                 if s[s_index] == '#':
#                     s_index -= 1
#                     s_backspace += 1
#                 else:
#                     if s_backspace > 0:
#                         s_index -= 1
#                         s_backspace -= 1
#                     else:
#                         break
#             while t_index >= 0: # 从后向前，消除t的#
#                 if t[t_index] == '#':
#                     t_index -= 1
#                     t_backspace += 1
#                 else:
#                     if t_backspace > 0:
#                         t_index -= 1
#                         t_backspace -= 1
#                     else:
#                         break
#             if s_index >= 0 and t_index >= 0: # 后半部分#消除完了，接下来比较当前位的值
#                 if s[s_index] != t[t_index]:
#                     return False
#             elif s_index >= 0 or t_index >= 0: # 一个字符串找到了待比较的字符，另一个没有，返回False
#                 return False
#             s_index -= 1
#             t_index -= 1
#         return True
#1047. 删除字符串中的所有相邻重复项#----abbaca----ca,
class Solution:
    def removeDuplicates(self, s: str) -> str:
        res = list()
        for item in s:
            if res and res[-1] == item:##===================================
                res.pop()##===================================
            else:
                res.append(item)
        return "".join(res)  # 字符串拼接


# #925. 长按键入----双指针
# 你的朋友正在使用键盘输入他的名字 name。偶尔，在键入字符 c 时，按键可能会被长按，而字符可能被输入 1 次或多次。
# 你将会检查键盘输入的字符 typed。如果它对应的可能是你的朋友的名字（其中一些字符可能被长按），那么就返回 True。
# 输入：name = "alex", typed = "aaleex"输出：true解释：'alex' 中的 'a' 和 'e' 被长按。
class Solution:
    def isLongPressedName(self, name: str, typed: str) -> bool:
        i, fast = 0, 0
        m, n = len(name) , len(typed)
        while i< m and fast < n:
            if name[i] == typed[fast]:#相同时向后匹配
                i += 1
                fast += 1
            else:
                if fast == 0:
                    return False # 如果第一位不相同，直接返回false
                # 判断边界为n-1,若为n会越界,例如name:"kikcxmvzi" typed:"kiikcxxmmvvzzz"
                while fast < n-1  and typed[fast] == typed[fast-1]:
                    fast += 1
                if name[i] == typed[fast]:
                    i += 1
                    fast += 1
                else:
                    return False
        #
        #
        #说明name没有匹配完
        if i < m:
            return False
        #说明type没有匹配完
        while fast < n:
            if typed[fast] == typed[fast-1]:
                fast += 1
            else:
                return False
        return True


##994腐烂的橘子_2d栈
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
def 单调递减栈__求右边第一个比自己大的xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
#739. 每日温度--要想观测到更高的气温，至少需要等待的天数。----单调递减栈-右边第一个比自己大的。
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        answer = [0]*len(temperatures)
        stack = []
        for i in range(0,len(temperatures)):
            while stack and temperatures[stack[-1]] < temperatures[i]:
                answer[stack[-1]]=i-stack[-1]##===================================
                stack.pop()##===================================
            stack.append(i)
        return answer
        #503. 下一个更大元素 II----单调递减栈
        # class Solution:
        #     def nextGreaterElements(self, nums: List[int]) -> List[int]:
                # dp = [-1] * len(nums)
                # stack = []
                # for i in range(len(nums)*2):
                #     while(len(stack) != 0 and nums[i%len(nums)] > nums[stack[-1]]):
                #             dp[stack[-1]] = nums[i%len(nums)]
                #             stack.pop()
                #     stack.append(i%len(nums))
                # return dp
#503. 下一个更大元素 II----单调递减栈(增小)
class Solution:#----单调递减栈
    def nextGreaterElements(self, nums: List[int]) -> List[int]:
        llll = len(nums)
        dp = [-1] * len(nums)* 2
        stack = []
        nums.extend(nums)
        for i in range(len(nums)):
            while stack and nums[stack[-1]]<nums[i]:
                dp[stack[-1]] = nums[i]
                stack.pop()
            stack.append(i)
        return dp[:llll]
#496. 下一个更大元素 I#----单调递减栈
# class Solution:#----单调递减栈
#     def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        # result = [-1]*len(nums1)
        # stack = [0]
        # for i in range(1,len(nums2)):
        #     # 情况一情况二
        #     if nums2[i]<=nums2[stack[-1]]:
        #          stack.append(i)
        #     # 情况三
        #     # else:
        #         while len(stack)!=0 and nums2[i]>nums2[stack[-1]]:
        #             if nums2[stack[-1]] in nums1:
        #                 index = nums1.index(nums2[stack[-1]])
        #                 result[index]=nums2[i]
        #             stack.pop()
        #         stack.append(i)
        # return result
#496. 下一个更大元素 I#----单调递减栈
class Solution:#----单调递减栈
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        result = [-1]*len(nums1)
        stack = []
        for i in range(0,len(nums2)):
                while stack and nums2[stack[-1]] < nums2[i]:
                    if nums2[stack[-1]] in nums1:
                        index = nums1.index(nums2[stack[-1]])
                        result[index]=nums2[i]
                    stack.pop()##===================================
                stack.append(i)
        return result
####===================================================================================================================================
####===================================================================================================================================
# 11. 盛最多水的容器====双指针法
# 给定一个长度为n 的整数数组 height。第i条线的两个端点(i,0)和(i,height[i])
# 找出其中的两条线，使得它们与 x 轴共同构成的容器可以容纳最多的水。
# 返回容器可以储存的最大水量。
# 直观方式是遍历数组中所有的两两组合，找到最大的容纳量，时间复杂度为N2。
class Solution:
    def maxArea(self, height: List[int]) -> int:
         i_left = 0 # i_left为左边沿的索引
         i_right = len(height)-1
         capacity = 0
         while i_left < i_right:##===================================
             v_left = height[i_left] # v_left为左边沿的高度
             v_right = height[i_right]
             new_capacity = (i_right-i_left) * min(v_left, v_right)
             capacity = max(capacity, new_capacity)
             if v_right > v_left:
                 i_left += 1
                 while i_left < i_right and v_left >= height[i_left]:
                     i_left += 1
             else:
                 i_right -= 1
                #  while i_left < i_right and v_right >= height[i_right]:
                #      i_right -= 1
         return capacity
#42. 接雨水----单调递减栈====水平方向
# 给定 n 个非负整数表示每个宽度为 1 的柱子的高度图，计算按此排列的柱子，下雨之后能接多少雨水。
# 示例 1：
# 输入：height = [0,1,0,2,1,0,1,3,2,1,2,1]
# 输出：6
# 解释：上面是由数组 [0,1,0,2,1,0,1,3,2,1,2,1] 表示的高度图，在这种情况下，可以接 6 个单位的雨水（蓝色部分表示雨水）。
# 示例 2：
# 输入：height = [4,2,0,3,2,5]
# 输出：9
#42.接雨水----单调递减栈====水平方向
class Solution:
    def trap(self, height) -> int:
        st =[]
        result = 0
        for i in range(0,len(height)):
            while st and height[st[-1]]<height[i]:
                midh = height[st[-1]]
                st.pop()##===================================
                if st!=[]:
                    h = min(height[i], height[st[-1]])    -midh
                    w = i-st[-1]-1
                    result+=h*w
            st.append(i)
        return result
# print(Solution().trap([0,1,0,2,1,0,1,3,2,1,2,1]))  ####5
##双指针：====主流====竖直方向
class Solution:
    def trap(self, height: List[int]) -> int:
        leftheight, rightheight = [0]*len(height), [0]*len(height)
        leftheight[0]=height[0]
        for i in range(1,len(height)):
            leftheight[i]=max(leftheight[i-1],height[i])
        rightheight[-1]=height[-1]
        for i in range(len(height)-2,-1,-1):
            rightheight[i]=max(rightheight[i+1],height[i])

        result = 0
        for i in range(0,len(height)):
            summ = min(leftheight[i],rightheight[i])-height[i]
            result += summ
        return result
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
def 单调递增栈__求右边第一个比自己小的xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
        #84. 柱状图中最大的矩形#----单调递增栈====主流====竖直方向
        # class Solution:
        #     def largestRectangleArea(self, heights: List[int]) -> int:
        #         if not heights:
        #             return 0
        #         heights_len = len(heights)
        #         res = 0
        #         i, j = 0, 0
        #         while i < heights_len:#动态规划##===================================
        #             min_h = heights[i]
        #             for j in range(i, heights_len):
        #                 min_h = min(min_h, heights[j])
        #                 res = max(res, min_h*(j - i + 1))
        #             i += 1
        #         return res


        # # 给定 n 个非负整数，用来表示柱状图中各个柱子的高度。每个柱子彼此相邻，且宽度为 1 。
        # # 求在该柱状图中，能够勾勒出来的矩形的最大面积。
        # # 输入: [2,1,5,6,2,3]
        # # 输出: 10
        # # 1暴力枚举 - 左右端点法（TLE）
        # class Solution:
        #     def largestRectangleArea(self, heights: List[int]) -> int:
        #         n, ans = len(heights), 0
        #         if n != 0:
        #             ans = heights[0]
        #         for i in range(n):
        #             height = heights[i]
        #             for j in range(i, n):
        #                 height = min(height, heights[j])
        #                 ans = max(ans, height*(j-i+1))
        #         return ans#时间复杂度：O(N^2)  #空间复杂度：O(1)
        # #1暴力枚举 - 中心扩展法（TLE）--------从高的角度--维护左右边界
        # class Solution:
        #     def largestRectangleArea(self, heights: List[int]) -> int:
        #         n = len(heights)
        #         l, r, ans = [-1] * n, [n] * n, 0
        #         for i in range(1, n):
        #             j = i - 1
        #             while j >= 0 and heights[j] >= heights[i]:
        #                 j -= 1
        #             l[i] = j
        #         for i in range(n-2, -1, -1):
        #             j = i + 1
        #             while j < n and heights[j] >= heights[i]:
        #                 j += 1
        #             r[i] = j
        #         ####
        #         for i in range(n):
        #             ans = max(ans, heights[i]*(r[i] - l[i] - 1))
        #         return ans#时间复杂度：O(N^2)  #空间复杂度：O(1)
        # # print(Solution().largestRectangleArea([2,1,5,6,2,3]))  ####10
        # class Solution:
        #     def largestRectangleArea(self, heights: List[int]) -> int:
        #         n = len(heights)
        #         l, r, ans = [-1] * n, [n] * n, 0
        #
        #         for i in range(1, n):
        #             j = i - 1
        #             while j >= 0 and heights[j] >= heights[i]:
        #                 j = l[j]
        #             l[i] = j
        #         for i in range(n - 2, -1, -1):
        #             j = i + 1
        #             while j < n and heights[j] >= heights[i]:
        #                 j = r[j]
        #             r[i] = j
        #         #
        #         for i in range(n):
        #             ans = max(ans, heights[i] * (r[i] - l[i] - 1))
        #         return ans
        # # print(Solution().largestRectangleArea([2,1,5,6,2,3]))  ####10


        # 2单调栈
        # class Solution:
        #     def largestRectangleArea(self, heights):
        #         stack = list()
        #         res, i = 0, 0
        #         while i < len(heights):####[2,1,5,6,2,3]
        #             aa=not stack
        #             if not stack or (heights[stack[-1]] <= heights[i]):
        #                 stack.append(i)
        #                 i += 1
        #             else:########heights[st[-1]] > heights[i]
        #                 # k = stack.pop()
        #                 # bb = heights[k] * ((i - stack[-1] - 1) if stack else i)
        #                 res = max(res,    heights[stack.pop()]*((i -stack[-1] -1) if stack    else i))
        #         ####
        #         while stack:
        #             res = max(res,    heights[stack.pop()]*((i -stack[-1] -1) if stack    else i))
        #         return res
        # print(Solution().largestRectangleArea([2,1,5,6,2,3]))  ####10
        # class Solution:
        #     def largestRectangleArea(self, heights: List[int]) -> int:
        #         n = len(heights)
        #         ans = 0
        #         stack = []
        #         heights =  [0] + heights + [0]
        #         for i in range(n + 2):
        #             while stack and heights[stack[-1]] > heights[i]:
        #                 ans = max(ans, heights[stack.pop(-1)] * (i - stack[-1] - 1))##===================================
        #             stack.append(i)
        #         return ans####时间复杂度：O(N)####时间复杂度：O(N)
        # print(Solution().largestRectangleArea([2,1,5,6,2,3]))  ####10
                            # class Solution:----单调递增栈
                            #     def largestRectangleArea(self, heights: List[int]) -> int:
                            #         heights.insert(0,0) # 数组头部加入元素0
                            #         heights.append(0) # 数组尾部加入元素0
                            #         st = [0]
                            #         result = 0
                            #         for i in range(1,len(heights)):
                            #             while st!=[] and heights[i]<heights[st[-1]]:
                            #                 midh = heights[st[-1]]
                            #                 st.pop()
                            #                 if st!=[]:
                            #                     minrightindex = i
                            #                     minleftindex = st[-1]
                            #                     summ = (minrightindex-minleftindex-1)*midh
                            #                     result = max(summ,result)
                            #             st.append(i)
                            #         return result
#84. 柱状图中最大的矩形#----单调递增栈====主流====竖直方向
class Solution:#----单调递增栈====主流====竖直方向
    def largestRectangleArea(self, heights) -> int:
        heights.insert(0,0) # 数组头部加入元素0
        heights.append(0) # 数组尾部加入元素0
        st = []
        result = 0
        for i in range(0,len(heights)):
            while st!=[] and heights[st[-1]]>heights[i]:
                midh = heights[st[-1]]
                st.pop()##===================================
                if st!=[]:
                    summ = (i-st[-1]-1)*midh
                    result = max(summ,result)
            st.append(i)
        return result
# print(Solution().largestRectangleArea([2,3,5,3,2]))  ####6
     class Solution:
         def largestRectangleArea(self, heights: List[int]) -> int:
             heights.append(-1)
             stack = [-1]
             maxv = 0
             for i in range(len(heights)):
                 if heights[stack[-1]] == heights[i]: #如果连续多个柱子等高，它们对应的矩形相同，用最后一个即可。
                     stack[-1] = i
                 else:
                     while heights[stack[-1]] > heights[i]:
                         tmp_i = stack.pop()
                         thisv = heights[tmp_i] * (i-stack[-1]-1)
                         maxv = max(maxv, thisv)
                     stack.append(i)
             return maxv
####===================================================================================================================================
##85. 最大矩形----单调栈https://leetcode-cn.com/problems/maximal-rectangle/solution/li-kou-jia-jia-si-chong-jie-fa-85-zui-da-qc8z/
##85. 最大矩形----单调栈https://leetcode-cn.com/problems/maximal-rectangle/solution/li-kou-jia-jia-si-chong-jie-fa-85-zui-da-qc8z/
##85. 最大矩形----单调栈https://leetcode-cn.com/problems/maximal-rectangle/solution/li-kou-jia-jia-si-chong-jie-fa-85-zui-da-qc8z/
##85. 最大矩形----单调栈https://leetcode-cn.com/problems/maximal-rectangle/solution/li-kou-jia-jia-si-chong-jie-fa-85-zui-da-qc8z/
#1暴力枚举 - 中心扩展法（TLE）--------从高的角度--维护左右边界
####ok----麻烦
# class Solution(object):
#     def maximalRectangle(self, matrix):
#         if not matrix:
#             return 0
#         m, n = len(matrix), len(matrix[0])####4 ####5
#         left = [0] * n####5
#         right = [n] * n####5
#         height = [0] * n####5
#         maxArea = 0
#         for i in range(m):
#             curleft = 0
#             curright = n
#             for j in range(n):
#                 if matrix[i][j] == '1':
#                     height[j] = height[j] + 1
#                 else:
#                     height[j] = 0
#             for j in range(n):
#                 if matrix[i][j] == '1':
#                     left[j] = max(left[j], curleft)
#                 else:
#                     left[j] = 0
#                     curleft = j + 1
#             for j in range(n - 1, -1, -1):
#                 if matrix[i][j] == '1':
#                     right[j] = min(right[j], curright)
#                 else:
#                     right[j] = n
#                     curright = j
#             for j in range(n):
#                 maxArea = max(maxArea, height[j] * (right[j] - left[j]))
#         return maxArea
##85. 最大矩形
class Solution:#----单调递增栈====主流====竖直方向
    def largestRectangleArea(self, heights: List[int]) -> int:
        n, heights = len(heights), [0]+heights+[0]
        st = []
        ans = 0
        for i in range(n + 2):
            while st and heights[st[-1]] > heights[i]:
                ans = max(ans,    heights[st.pop(-1)] * (i - st[-1] - 1))
            st.append(i)
        return ans
    def maximalRectangle(self, matrix: List[List[str]]) -> int:
        m = len(matrix)####4
        n = len(matrix[0])####5
        heights = [0] * n####5
        ans = 0
        for i in range(m):####4
            for j in range(n):####5
                if matrix[i][j] == "0":
                    heights[j] = 0
                else:
                    heights[j] += 1
            ans = max(ans, self.largestRectangleArea(heights))##===================================
        return ans####时间复杂度：$$O(M * N)$$  空间复杂度：$$O(N)$$
    # class Solution:
    #     def maximalRectangle(self, matrix: List[List[str]]) -> int:
    #         if not matrix or not matrix[0]: return 0
    #         heights = [0] * len(matrix[0])
    #         maxv = 0
    #
    #         def get_max_height(heights):
    #             heights.append(-1)
    #             stack = [-1]
    #             maxv = 0
    #             for i in range(len(heights)):
    #                 while heights[i] < heights[stack[-1]]:
    #                     i_height = stack.pop()
    #                     width = i - stack[-1] - 1
    #                     tmp = width * heights[i_height]
    #                     if tmp > maxv:
    #                         maxv = tmp
    #                 if heights[i] == heights[stack[-1]]:
    #                     stack[-1] = i
    #                 else:
    #                     stack.append(i)
    #             del heights[-1]
    #             return maxv
    #
    #         for row in matrix:
    #             heights = [heights[i] + 1 if row[i] == '1' else 0 for i in range(len(heights))]
    #             print(heights)
    #             tmp = get_max_height(heights)
    #             if tmp > maxv:
    #                 maxv = tmp
    #         return maxv
# print(Solution().maximalRectangle([["1","0","1","0","0"],["1","0","1","1","1"],["1","1","1","1","1"],["1","0","0","1","0"]]))  ####6
# 3动态规划----错误
# # 给定一个仅包含 0 和 1 、大小为 rows x cols 的二维二进制矩阵，找出只包含 1 的最大矩形，并返回其面积。
# # 输入：matrix = [["1","0","1","0","0"],["1","0","1","1","1"],["1","1","1","1","1"],["1","0","0","1","0"]]
# # 输出：6
# # 解释：最大矩形如上图所示。
# class Solution:
#     def maximalRectangle(self, matrix: List[List[str]]) -> int:
#         m = len(matrix)
#         n = len(matrix[0])
#         maxarea = 0
#         dp = [[0]*n for _ in range(m)]
#         for i in range(m):#遍历每一列
#             for j in range(n):#遍历每一行
#                 if matrix[i][j] == 0:
#                     continue
#                 width = dp[i][j] = dp[i][j-1] + 1 if j else 1#计算最大宽度并使用它更新dp
#                 for k in range(i,-1,-1):#倒序遍历每一行
#                     width = min(width , dp[k][j])#最小宽度（同一列 上下几行的最小【最大宽度】）
#                     maxarea = max(maxarea , width*(i - k + 1)) #同一列上下几行的最小【最大宽度】*行数=当前行最大面积
#         return maxarea
# # print(Solution().maximalRectangle([["1","0","1","0","0"],["1","0","1","1","1"],["1","1","1","1","1"],["1","0","0","1","0"]]))  ####20
####===================================================================================================================================


class Solution:
    def countGoodRectangles(self, rectangles: List[List[int]]) -> int:
        a = []
        for width, height in rectangles:
            cur_square_len = min(width, height)  # 当前矩形可以切出的最大正方形的边长
            a.append(cur_square_len)
        return a.count(max(a))
# print(Solution().countGoodRectangles([[5,8],[3,9],[5,12],[16,5]]))  ####20



