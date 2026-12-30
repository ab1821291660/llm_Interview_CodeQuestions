from typing import List
import collections.deque
import sys




class 打家劫舍xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
#198. 打家劫舍
# 你是一个专业的小偷，计划偷窃沿街的房屋。每间房内都藏有一定的现金，
# 影响你偷窃的唯一制约因素就是相邻的房屋装有相互连通的防盗系统，如果两间相邻的房屋在同一晚上被小偷闯入，系统会自动报警。
# 给定一个代表每个房屋存放金额的非负整数数组，计算你 不触动警报装置的情况下 ，一夜之内能够偷窃到的最高金额。
# 示例 1：
# 输入：[1,2,3,1]
# 输出：4
# 解释：偷窃 1 号房屋 (金额 = 1) ，然后偷窃 3 号房屋 (金额 = 3)。
#      偷窃到的最高金额 = 1 + 3 = 4 。
class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        if len(nums) == 1:
            return nums[0]
        dp = [0] * len(nums)
        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1])
        for i in range(2, len(nums)):
            dp[i] = max(dp[i-2]+nums[i],  dp[i-1])
        return dp[-1]
#213. 打家劫舍 II
# 你是一个专业的小偷，计划偷窃沿街的房屋，每间房内都藏有一定的现金。这个地方所有的房屋都 围成一圈 ，这意味着第一个房屋和最后一个房屋是紧挨着的。
# 同时，相邻的房屋装有相互连通的防盗系统，如果两间相邻的房屋在同一晚上被小偷闯入，系统会自动报警 。
# 给定一个代表每个房屋存放金额的非负整数数组，计算你 在不触动警报装置的情况下 ，今晚能够偷窃到的最高金额。
# 示例 1：
# 输入：nums = [2,3,2]
# 输出：3
# 解释：你不能先偷窃 1 号房屋（金额 = 2），然后偷窃 3 号房屋（金额 = 2）, 因为他们是相邻的。
# 示例 2：
# 输入：nums = [1,2,3,1]
# 输出：4
# 解释：你可以先偷窃 1 号房屋（金额 = 1），然后偷窃 3 号房屋（金额 = 3）。
#      偷窃到的最高金额 = 1 + 3 = 4 。
class Solution:
    def rob(self, nums: List[int]) -> int:
      n = len(nums)
      if n== 0:
        return 0
      if n == 1:
        return nums[0]
      # result1 = self.robRange(nums, 0, n - 2)
      # result2 = self.robRange(nums, 1, n - 1)
      result1 = self.robRange(nums[0:n-1])
      result2 = self.robRange(nums[1:n])
      return max(result1 , result2)
    #
    #
    def robRange(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        if len(nums) == 1:
            return nums[0]
        dp = [0] * len(nums)
        dp[0] = nums[0]
        dp[1] = max(nums[0], nums[1])
        for i in range(2, len(nums)):
            dp[i] = max(dp[i-2]+nums[i], dp[i-1])
        return dp[-1]
    # def robRange(self, nums: List[int], start: int, end: int) -> int:
    #   if end == start:
    #       return nums[start]
    #   dp = [0] * len(nums)
    #   dp[start] = nums[start]
    #   dp[start + 1] = max(nums[start], nums[start + 1])
    #   for i in range(start + 2, end + 1):
    #     dp[i] = max(dp[i -2] + nums[i], dp[i - 1])
    #   return dp[end]
res = Solution().rob([1,2,3,1])
print(res)


#337. 打家劫舍 III
# 在上次打劫完一条街道之后和一圈房屋后，小偷又发现了一个新的可行窃的地区。这个地区只有一个入口，我们称之为“根”。
# 除了“根”之外，每栋房子有且只有一个“父“房子与之相连。一番侦察之后，聪明的小偷意识到“所有房屋类似于一棵二叉树”。
# 如果两个直接相连的房子在同一天晚上被打劫，房屋将自动报警。计算在不触动警报的情况下，小偷一晚能够盗取的最高金额。
# 示例 1:
# 输入: [3,2,3,null,3,null,1]
#      3
#     / \
#    2   3
#     \   \
#      3   1
# 输出: 7
# 解释: 小偷一晚能够盗取的最高金额 = 3 + 3 + 1 = 7.
# Definition for a binary tree node.
# 对于树的话，首先就要想到遍历方式，前中后序（深度优先搜索）还是层序遍历（广度优先搜索）。
# 本题一定是要后序遍历，因为通过递归函数的返回值来做下一步计算。
# 与198.打家劫舍，213.打家劫舍II一样，关键是要讨论当前节点抢还是不抢。
# 如果抢了当前节点，两个孩子就不能动，如果没抢当前节点，就可以考虑抢左右孩子（注意这里说的是“考虑”）
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def rob(self, root: TreeNode) -> int:
        result = self.rob_tree(root)
        return max(result[0], result[1])
    def rob_tree(self, node):
        if node is None:
            return (0, 0)  # (偷当前节点金额，不偷当前节点金额)
        left = self.rob_tree(node.left)
        right = self.rob_tree(node.right)
        val1 = node.val + left[1] + right[1]  # 偷当前节点，不能偷子节点
        val2 = max(left[0], left[1]) + max(right[0], right[1])  # 不偷当前节点，可偷可不偷子节点
        return (val1, val2)



print("##===================================##===================================")
print("##===================================##===================================")
print("##===================================##===================================")
print("##===================================##===================================")
class 买卖股票xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
# LeetCode：121. 买卖股票的最佳时机（python）
#
# LeetCode：122. 买卖股票的最佳时机 II（python）
#
# LeetCode：123. 买卖股票的最佳时机 III（python）
#
# LeetCode：188. 买卖股票的最佳时机 IV（python）
#
# LeetCode：309. 最佳买卖股票时机含冷冻期（python）
#
# LeetCode：714. 买卖股票的最佳时机含手续费（python）
# ————————————————
# 版权声明：本文为CSDN博主「痴迷、淡然~」的原创文章，遵循CC 4.0 BY-SA版权协议，转载请附上原文出处链接及本声明。
# 原文链接：https://blog.csdn.net/qq_36512295/article/details/100761654




print("##===================================##===================================")
# 121. 买卖股票的最佳时机----知乎
            class Solution:
                def maxProfit(self, prices: List[int]) -> int:
                    if len(prices) <= 1:
                        return 0
                    max_income = 0
                    tmp_min = prices[0]
                    for i in range(1, len(prices)):
                        tmp_income = prices[i] - tmp_min
                        max_income = max(max_income, tmp_income)
                        tmp_min = min(tmp_min, prices[i])
                    return max_income
# 121. 买卖股票的最佳时机
# 给定一个数组 prices ，它的第 i 个元素 prices[i] 表示一支给定股票第 i 天的价格。
# 你只能选择 某一天 买入这只股票，并选择在 未来的某一个不同的日子 卖出该股票。设计一个算法来计算你所能获取的最大利润。
# 返回你可以从这笔交易中获取的最大利润。如果你不能获取任何利润，返回 0 。
# 输入：[7,1,5,3,6,4]
# 输出：5
# 解释：在第 2 天（股票价格 = 1）的时候买入，在第 5 天（股票价格 = 6）的时候卖出，最大利润 = 6-1 = 5 。
#      注意利润不能是 7-1 = 6, 因为卖出价格需要大于买入价格；同时，你不能在买入前卖出股票。
# 方法一：暴力法----二次遍历----此方法会超时
class Solution:# 时间复杂度：O(n^2)  # 空间复杂度：O(1)
    def maxProfit(self, prices: List[int]) -> int:
        ans = 0
        for i in range(len(prices)):
            for j in range(i + 1, len(prices)):
                ans = max(ans, prices[j]-prices[i])
        return ans
print(Solution().maxProfit([7,1,5,3,6,4]))####5
# 方法二：贪心法----一次遍历####https://blog.csdn.net/ggdhs/article/details/92380969
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        low = float("inf")#minprice = int(1e9)
        result = 0
        for i in range(len(prices)):
            low = min(low, prices[i]) #取最左最小价格
            result = max(result, prices[i]-low) #直接取最大区间利润
        return result
# class Solution:
#     def maxProfit(self, prices: List[int]) -> int:
#         minprice = int(1e9)#low = float("inf")
#         maxprofit = 0
#         for price in prices:
#             minprice = min(minprice,    price)
#             maxprofit = max(maxprofit,    price-minprice)
#         return maxprofit
# class Solution:
#     def maxProfit(self, prices: List[int]) -> int:
#         minPrice = float("inf")
#         maxProfit = 0
#         for num in prices:
#             if num < minPrice:
#                 minPrice = num
#             if num-minPrice > maxProfit:
#                 maxProfit = num-minPrice
#         return maxProfit
# 方法三：动态规划# 时间复杂度：O(n)--空间复杂度：O(n)https://leetcode-cn.com/problems/best-time-to-buy-and-sell-stock/solution/121-mai-mai-gu-piao-de-zui-jia-shi-ji-ba-lx8t/
#动态规划：版本一
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        length = len(prices)
        if len == 0:
            return 0
        dp = [[0] * 2 for _ in range(length)]
        dp[0][0] = -prices[0]
        dp[0][1] = 0
        for i in range(1, length):
            dp[i][0] = max(dp[i-1][0], -prices[i])
            dp[i][1] = max(dp[i-1][1], prices[i] + dp[i-1][0])
        return dp[-1][1]
#动态规划：版本二
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        length = len(prices)
        dp = [[0] * 2 for _ in range(2)] #注意这里只开辟了一个2 * 2大小的二维数组
        dp[0][0] = -prices[0]
        dp[0][1] = 0
        for i in range(1, length):
            dp[i % 2][0] = max(dp[(i-1) % 2][0], -prices[i])
            dp[i % 2][1] = max(dp[(i-1) % 2][1], prices[i] + dp[(i-1) % 2][0])
        return dp[(length-1) % 2][1]
#
#
#
#
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        dp = [[0]*2 for _ in range(n)]
        dp[0][0] = -prices[0]
        dp[0][1] = 0
        for i in range(1, n):
            dp[i][0] = max(dp[i-1][0],    -prices[i])
            dp[i][1] = max(dp[i-1][1],    dp[i-1][0]  +prices[i])
            print(dp)####买入股票现金就是-prices[i]，这是一个负数。
            ##持有##不持有
            [[-7, 0], 
             [-1, 0],
             [-1, 4],
             [-1, 4], 
             [-1, 5],
             [-1, 5]]
        return dp[-1][1]
print(Solution().maxProfit([7,1,5,3,6,4]))####5
####动态数组优化
####动态数组优化
####动态数组优化
####动态数组优化
# class Solution:
#     def maxProfit(self, prices: List[int]) -> int:
#         if len(prices) == 0:
#             return 0
#         n = len(prices)
#         dp_0_0 = 0   # 不持有
#         dp_0_1 = -prices[0]   # 持有
#         for i in range(1,n):
#             dp_0_0 = max(dp_0_0,dp_0_1 + prices[i])
#             dp_0_1 = max(dp_0_1,-prices[i])
#         return dp_0_0
print("##===================================##===================================")
# 122. 买卖股票的最佳时机 II
# #给定一个数组 prices ，其中 prices[i] 是一支给定股票第 i 天的价格。
# 设计一个算法来计算你所能获取的最大利润。你可以尽可能地完成更多的交易（多次买卖一支股票）。
# 注意：你不能同时参与多笔交易（你必须在再次购买前出售掉之前的股票）。
# 示例 1:
# 输入: prices = [7,1,5,3,6,4]
# 输出: 7
# 解释: 在第 2 天（股票价格 = 1）的时候买入，在第 3 天（股票价格 = 5）的时候卖出, 这笔交易所能获得利润 = 5-1 = 4 。
#      随后，在第 4 天（股票价格 = 3）的时候买入，在第 5 天（股票价格 = 6）的时候卖出, 这笔交易所能获得利润 = 6-3 = 3 。
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit = 0
        i = 0
        while i < len(prices) - 1:
            if prices[i + 1] > prices[i]:
                profit += prices[i + 1] - prices[i]
            i = i + 1
        return profit
print(Solution().maxProfit([7,1,5,3,6,4]))####5


# class Solution:
#     def maxProfit(self, prices: List[int]) -> int:
#         dp = [[0 for j in range(2)] for i in range(len(prices))]
#         # init
#         for i in range(len(prices)):
#             dp[i][0] = max( (dp[i-1][0] if i>=1 else 0), (dp[i-1][1] if i>=1 else -float('inf')) + prices[i])
#             dp[i][1] = max( (dp[i-1][1] if i>=1 else -float('inf')), (dp[i-1][0] if i>=1 else 0) - prices[i])
#         return dp[len(prices)-1][0]


print("##===================================##===================================")
# 123. 买卖股票的最佳时机 III
#https://leetcode-cn.com/problems/best-time-to-buy-and-sell-stock-iii/solution/mai-mai-gu-piao-de-zui-jia-shi-ji-iii-by-wrnt/
class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        buy1 = buy2 = -prices[0]
        sell1 = sell2 = 0
        for i in range(1, n):
            buy1 = max(buy1, -prices[i])
            sell1 = max(sell1, buy1 + prices[i])
            buy2 = max(buy2, sell1 - prices[i])
            sell2 = max(sell2, buy2 + prices[i])
        return sell2




