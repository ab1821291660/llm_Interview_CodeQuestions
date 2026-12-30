# coding:utf-8
#https://programmercarl.com/##===================================##===================================##===================================##===================================
from typing import List
import collections.deque
import sys







def 路径xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
# 62不同路径====所有路径----
# 一个机器人位于一个 m x n 网格的左上角 （起始点在下图中标记为 “Start” ）。
# 机器人每次只能向下或者向右移动一步。机器人试图达到网格的右下角（在下图中标记为 “Finish” ）。
# 问总共有多少条不同的路径？
# 输入：m = 3, n = 7
# 输出：28
class Solution: # 动态规划
    def uniquePaths(self, m: int, n: int) -> int:
        # dp[i][j]代表到达（i,j）格有多少种路径
        dp = [[1 for i in range(n)] for j in range(m)]#[[1]*n for _ in range(m)]
        # 可以直接从1开始遍历，因为当row或column等于0时，整个矩阵变成了一维向量，只有走直线这一种走法
        for i in range(1, m):
            for j in range(1, n):
                # 动态规划转移矩阵, 因为既可以从左边格子走过来，也可以从上边格子走过来，因此等于这两种方式的路径之和
                dp[i][j] = dp[i][j-1] + dp[i-1][j]##===================================
        return dp[m-1][n-1]#dp[-1][-1]##===================================
####滚动数组优化
####滚动数组优化O(m)
# print("滚动数组思想优化O(m)")
# print("滚动数组思想优化O(m)")
# class Solution:
#     def uniquePaths(self, m: int, n: int) -> int:
#         dp = [1] * n
#         for row in range(1, m):
#             for column in range(1, n):
#                 # 当前dp[column] = 上一行dp[column] + 当前dp[column-1]
#                 dp[column] = dp[column] + dp[column - 1]##===================================
#         return dp[-1]##===================================

                # class Solution:           ####3    ####7
                #     def uniquePaths(self, m: int, n: int) -> int:
                #         # dp = [[1]*n] + [[1]+[0]*(n-1) for _ in range(m-1)]
                #         #
                #         dp = [[0 for j in range(n)]    for i in range(m)]####[[0]*(n)    for i in range(m)]
                #         for i in range(m):
                #             dp[i][0] = 1
                #         for j in range(n):
                #             dp[0][j] = 1
                #         print(dp)
                #         #
                #         [[1, 1, 1, 1, 1, 1, 1],
                #          [1, 0, 0, 0, 0, 0, 0],
                #          [1, 0, 0, 0, 0, 0, 0]]
                #         #
                #         [[1, 1, 1, 1, 1, 1, 1],
                #          [1, 2, 3, 4, 5, 6, 7],
                #          [1, 3, 6, 10, 15, 21, 28]]
                #         ##===================================
                #         for i in range(1, m):
                #             for j in range(1, n):
                #                 dp[i][j] = dp[i][j-1]    +dp[i-1][j]
                #         print(dp)
                #         return dp[m-1][n-1]####dp[-1][-1]
                # print(Solution().uniquePaths(3,7))####28
                #
                #
                # 125====01背包问题----参考的01背包问题
                # def back(c, w, v):####c==10  ####[2, 3, 5, 7]  ####[1, 5, 2, 4]
                #     # dp = [[0] * (c + 1)     for i in range(len(w) + 1)]  # 动态规划矩阵
                #     dp = [[0  for j in range(c + 1)]     for i in range(len(w) + 1)]####4+1-8+1
                #     for i in range(1, len(w)+1):####4+1
                #         for j in range(1, c+1):####8+1
                #             if (j>=w[i-1]):
                #                 dp[i][j] = max(dp[i][j],    dp[i-1][j],    dp[i-1][j-w[i-1]]  +v[i-1])
                #             else:
                #                 dp[i][j] = dp[i-1][j]
                #     print(dp)
print("##====")
print("##====")
print("##====")
print("##====")
# 63不同路径====所有路径----障碍物----
# 一个机器人位于一个 m x n 网格的左上角 （起始点在下图中标记为“Start” ）。
# 机器人每次只能向下或者向右移动一步。机器人试图达到网格的右下角（在下图中标记为“Finish”）。
# 现在考虑网格中有障碍物。那么从左上角到右下角将会有多少条不同的路径？
# 输入：obstacleGrid = [[0,0,0],[0,1,0],[0,0,0]]
# 输出：2
# 解释：
# 3x3 网格的正中间有一个障碍物。
# 从左上角到右下角一共有 2 条不同的路径：
# 1. 向右 -> 向右 -> 向下 -> 向下
# 2. 向下 -> 向下 -> 向右 -> 向右
# 很显然我们可以给出一个时间复杂度O(nm)并且空间复杂度也是O(nm) 的实现，由于这里 f(i, j)f(i,j) 只与 f(i - 1, j)f(i−1,j) 和 f(i, j - 1)f(i,j−1) 相关，
class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        row = len(obstacleGrid)
        col = len(obstacleGrid[0])
        dp = [[0 for _ in range(col)] for _ in range(row)]
        #
        dp[0][0] = 1 if obstacleGrid[0][0] != 1     else 0
        if dp[0][0] == 0:
            return 0  # 如果第一个格子就是障碍，return 0
        # 第一行
        for i in range(1, col):
            if obstacleGrid[0][i] != 1:
                dp[0][i] = dp[0][i-1]
        # 第一列
        for i in range(1, row):
            if obstacleGrid[i][0] != 1:
                dp[i][0] = dp[i-1][0]
        # print(dp)

        for i in range(1, row):
            for j in range(1, col):
                if obstacleGrid[i][j] != 1:##===================================
                    dp[i][j] = dp[i-1][j] + dp[i][j-1]
        return dp[-1][-1]

# class Solution:
#     def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
#         m = len(obstacleGrid)####3
#         n = len(obstacleGrid[0])####3
#         if m == 0 or n == 0:
#             return 0
#         dp = [[0]*n for i in range(m)]  # 初始化dp数组元素全0memo = [[0 for j in range(n)]for i in range(m)]
#         if obstacleGrid[0][0] == 1:
#             return 0
#         dp[0][0] = 1
#         ####
#         # 针对第一列的某个位置判断是否有障碍物，决定该处dp取值
#         for i in range(m):####列
#             if obstacleGrid[i][0] == 1:
#                 break
#             else:
#                 dp[i][0] = 1
#         # 针对第一行的的某个位置判断是否有障碍物，决定该处dp取值
#         for j in range(n):
#             if obstacleGrid[0][j] == 1:
#                 break####退出循环
#             else:
#                 dp[0][j] = 1
#         print(dp)
#         [[1, 1, 1],
#          [1, 0, 0],
#          [1, 0, 0]]
#         #
#         [[1, 1, 1],
#          [1, 0, 1],
#          [1, 1, 2]]
#         ##===================================
#         for i in range(1, m):
#             for j in range(1, n):
#                 # if obstacleGrid[i][j] == 1:#有障碍物时，dp[i][j]=0
#                 #     continue
#                 # dp[i][j] = dp[i-1][j] + dp[i][j-1] #没有障碍物时
#                 if obstacleGrid[i][j] == 1:#有障碍物时，dp[i][j]=0
#                     dp[i][j] = 0
#                 else:
#                     dp[i][j] = dp[i-1][j] + dp[i][j-1] #没有障碍物时
#         print(dp)
#         return dp[-1][-1]####dp[m-1][n-1]
# s=Solution()
# t=[
#   [1,0,0],
#   [0,1,0],
#   [0,0,0]
# ]
# m=[[0,1,0],
#    [0,0,0]]
# [[1, 0, 0],
#  [1, 0, 0]]
# #
# [[1, 0, 0],
#  [1, 1, 1]]
# print(s.uniquePathsWithObstacles(t))
# print(s.uniquePathsWithObstacles(m))
####滚动数组优化
####滚动数组优化O(m)
print("滚动数组思想优化O(m)")
print("滚动数组思想优化O(m)")
# 时间复杂度O(nm)---空间复杂度是O(m)
# 我们可以运用「滚动数组思想」把空间复杂度优化称 O(m)O(m)。「滚动数组思想」是一种常见的动态规划优化方法，在我们的题目中已经多次使用到，
# 例如「剑指 Offer 46. 把数字翻译成字符串」、「70. 爬楼梯」等，当我们定义的状态在动态规划的转移方程中只和某几个状态相关的时候，就可以考虑这种优化方法，目的是给空间复杂度「降维」。
# 如果你还不知道什么是「滚动数组思想」，一定要查阅相关资料进行学习哦。
####
# 代码中给出了使用「滚动数组思想」优化后的实现。
# 回顾这道题，其实这类动态规划的题目在题库中也出现过多次，例如「221. 最大正方形」、「1162. 地图分析」等。他们都以二维坐标作为状态，大多数都可以使用滚动数组进行优化。如果我们熟悉这类问题，可以一眼看出这是一个动态规划问题。
# 当我们不熟悉的时候，怎么想到用动态规划来解决这个问题呢？我们需要从问题本身出发，寻找一些有用的信息，例如本题中：(i, j)(i,j) 位置只能从 (i - 1, j)(i−1,j) 和 (i, j - 1)(i,j−1) 走到，这样的条件就是在告诉我们这里转移是 「无后效性」 的，f(i, j)f(i,j) 和任何的无关。
# 动态规划的题目分为两大类，一种是求最优解类，典型问题是背包问题，另一种就是计数类，比如这里的统计方案数的问题，它们都存在一定的递推性质。前者的递推性质还有一个名字，叫做 「最优子结构」 ——即当前问题的最优解取决于子问题的最优解，后者类似，当前问题的方案数取决于子问题的方案数。所以在遇到求方案数的问题时，我们可以往动态规划的方向考虑。
class Solution2:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]):
        m = len(obstacleGrid)####3
        n = len(obstacleGrid[0])####3
        row = [0]*n####0-0-0
        row[0] = 1 # 初始化矩阵，col的第一个位置置1，否则大家算完全是0，row在后面用于存储当前位置上一行的步数情况
        for i in range(m):
            col = 0 # col用于存储当前位置左边的步数信息
            for j in range(n):
                if obstacleGrid[i][j] == 1:
                    col = 0 # 如果当前位置是障碍物，则置0，表示怎么也无法抵达该位置
                else:
                    col = col+row[j] # 当前位置的步数等于左边加上边
                row[j] = col # 更新row中的元素，在下一轮迭代中，row表示上一行的步数信息
        print(row)####1-0-0
                  ####1-1-1
        return col
t=[[0,1,0],
   [0,0,0]]
print(Solution2().uniquePathsWithObstacles(t))
##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
        ####64最大路径和====最大奖励
        # 输入:
        # # [
        # #   [1,3,1],
        # #   [1,5,1],
        # #   [4,2,1]
        # # ]
        # # 输出: 7
        # # 解释: 因为路径 1→3→1→1→1 的总和最小
        class Solution3:
            def minPathSum(self, grid: List[List[int]]) -> int:
                m = len(grid)
                n = len(grid[0])
                if m == 0 and n == 0:
                    return 0
                dp = [[0 for j in range(n)]     for i in range(m)]
                dp[0][0] = grid[0][0]
                # 第一行
                for j in range(1, n):
                    dp[0][j] = dp[0][j-1] + grid[0][j]
                # 第一列
                for i in range(1, m):
                    dp[i][0] = dp[i-1][0] + grid[i][0]
                print(dp)

                for i in range(1, m):
                    for j in range(1, n):
                        dp[i][j] = grid[i][j]    +max(dp[i][j-1], dp[i-1][j])##===================================
                print(dp)
                return dp[-1][-1]####12
        [[1, 4, 5],
         [2, 0, 0],
         [6, 0, 0]]
        #
        [[1, 4, 5],
         [2, 9, 10],
         [6, 11, 12]]
        grid = [[1,3,1],
                [1,5,1],
                [4,2,1]]
        print(Solution3().minPathSum(grid))
#
#
# 剑指 Offer 47. 礼物的最大价值
# 在一个m*n 的棋盘的每一格都放有一个礼物，都有一定的价值（价值大于 0）。
# 左上角开始并每次向右或者向下移动一格、直到到达棋盘的右下角。
# 给定一个棋盘及其上面的礼物的价值，请计算你最多能拿到多少价值的礼物？
# 输入:
# [  [1,3,1],
#   [1,5,1],
#   [4,2,1]]
# 输出: 12
# 解释: 路径 1→3→5→2→1 可以拿到最多价值的礼物
class Solution:
    def maxValue(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        if m == 0 and n == 0:
            return 0   #[[0]*column for _ in range(row)]
        dp = [[0 for j in range(n)] for i in range(m)]
        dp[0][0] = grid[0][0]
        # 第一行
        for j in range(1, n):
            dp[0][j] = dp[0][j - 1] + grid[0][j]
        # 第一列
        for i in range(1, m):
            dp[i][0] = dp[i - 1][0] + grid[i][0]
        print(dp)

        for i in range(1,m):
            for j in range(1, n):
                dp[i][j] = grid[i][j]    +max(dp[i][j-1], dp[i-1][j])
        return dp[-1][-1]
        # def maxValue(self, grid: List[List[int]]) -> int:
        #     for i in range(len(grid)):
        #         for j in range(len(grid[0])):
        #             if i == 0 and j == 0:
        #                 continue
        #             if i == 0:
        #                 grid[i][j] += grid[i][j - 1]
        #             elif j == 0:
        #                 grid[i][j] += grid[i - 1][j]
        #             else:
        #                 grid[i][j] += max(grid[i][j - 1], grid[i - 1][j])
        #     return grid[-1][-1]


#174. 地下城游戏
# 一些恶魔抓住了公主（P）并将她关在了地下城的右下角。地下城是由 M x N 个房间组成的二维网格。我们英勇的骑士（K）最初被安置在左上角的房间里，他必须穿过地下城并通过对抗恶魔来拯救公主。
# 骑士的初始健康点数为一个正整数。如果他的健康点数在某一时刻降至 0 或以下，他会立即死亡。
# 有些房间由恶魔守卫，因此骑士在进入这些房间时会失去健康点数（若房间里的值为负整数，则表示骑士将损失健康点数）；其他房间要么是空的（房间里的值为 0），要么包含增加骑士健康点数的魔法球（若房间里的值为正整数，则表示骑士将增加健康点数）。
# 为了尽快到达公主，骑士决定每次只向右或向下移动一步。
# 编写一个函数来计算确保骑士能够拯救到公主所需的最低初始健康点数。
# 例如，考虑到如下布局的地下城，
# 如果骑士遵循最佳路径 右 -> 右 -> 下 -> 下，
# 则骑士的初始健康点数至少为 7。
# -2 (K)	-3	3
# -5	-10	1
# 10	30	-5 (P)
class Solution:#----从右下到左上----
    def calculateMinimumHP(self, dungeon: List[List[int]]) -> int:
        n, m = len(dungeon), len(dungeon[0])
        BIG = 10**9
        dp = [[BIG] * (m + 1) for _ in range(n + 1)]
        dp[n][m - 1] = dp[n - 1][m] = 1
        for i in range(n - 1, -1, -1):
            for j in range(m - 1, -1, -1):
                minn = min(dp[i + 1][j], dp[i][j + 1])
                dp[i][j] = max(minn - dungeon[i][j], 1)
        return dp[0][0]
##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
####64最小路径和==LCR 099. 最小路径和====最小代价----代码ok----https://leetcode.cn/problems/0i0mDW/description/----
# 输入:
# # [
# #   [1,3,1],
# #   [1,5,1],
# #   [4,2,1]
# # ]
# # 输出: 7
# # 解释: 因为路径 1→3→1→1→1 的总和最小
                # class Solution:
                #     def minPathSum(self, grid: List[List[int]]) -> int:
                #         row = len(grid)
                #         column = len(grid[0])
                #         matrix = [[0]*column for _ in range(row)] #保存grid中每格的最小路径和
                #         # 第一行元素只能沿着第一行走，路径唯一，直接求出相应路径和
                #         tmp_sum = 0
                #         for i in range(column):
                #             tmp_sum += grid[0][i]
                #             matrix[0][i] = tmp_sum
                #         # 第一列元素类似，路径唯一，直接求路径和
                #         tmp_sum = 0
                #         for i in range(row):
                #             tmp_sum += grid[i][0]
                #             matrix[i][0] = tmp_sum
                #         # 只能向下或向右走，则要么从上边一格走下来，要么从左边一格走过来
                #         # 每格的最小路径和就是min(上边走下来的路径和，左边走过来的路径和)
                #         for i in range(1,row):
                #             for j in range(1,column):
                #                 matrix[i][j] = min(matrix[i][j-1],matrix[i-1][j]) + grid[i][j]
                #         return matrix[-1][-1]
class Solution3:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        if m == 0 and n == 0:
            return 0
        dp = [[0 for j in range(n)]     for i in range(m)]#[[0]*column for _ in range(row)]
        dp[0][0] = grid[0][0]
        # 第一行
        for j in range(1, n):
            dp[0][j] = dp[0][j-1] + grid[0][j]
        # 第一列
        for i in range(1, m):
            dp[i][0] = dp[i-1][0] + grid[i][0]
        print(dp)

        for i in range(1, m):
            for j in range(1, n):
                dp[i][j] = grid[i][j]    +min(dp[i][j-1], dp[i-1][j])##===================================
        print(dp)
        return dp[-1][-1]####7
            # class Solution:
            #     def minPathSum(self, grid: List[List[int]]) -> int:
            #         if not grid or not grid[0]:
            #             return 0
            #
            #         rows, columns = len(grid), len(grid[0])
            #         dp = [[0] * columns for _ in range(rows)]
            #         dp[0][0] = grid[0][0]
            #         for i in range(1, rows):
            #             dp[i][0] = dp[i - 1][0] + grid[i][0]
            #         for j in range(1, columns):
            #             dp[0][j] = dp[0][j - 1] + grid[0][j]
            #         for i in range(1, rows):
            #             for j in range(1, columns):
            #                 dp[i][j] = min(dp[i - 1][j], dp[i][j - 1]) + grid[i][j]
            #         return dp[rows - 1][columns - 1]
[[1, 4, 5],
 [2, 0, 0],
 [6, 0, 0]]
#
[[1, 4, 5],
 [2, 7, 6],
 [6, 8, 7]]
grid = [[1,3,1],
        [1,5,1],
        [4,2,1]]
print(Solution3().minPathSum(grid))
print("##===================================##===================================")
print("##===================================##===================================")
def 杨辉三角____xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
#118. 杨辉三角
# 给定一个非负整数 numRows，生成「杨辉三角」的前 numRows 行。
# 在「杨辉三角」中，每个数是它左上方和右上方的数的和。
# 输入: numRows = 5输出: [[1],[1,1],[1,2,1],[1,3,3,1],[1,4,6,4,1]]
# 输入: numRows = 1输出: [[1]]
class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        ret = list()
        for i in range(numRows):
            row = list()
            for j in range(0, i + 1):
                if j == 0 or j == i:
                    row.append(1)
                else:
                    row.append(ret[i - 1][j] + ret[i - 1][j - 1])
            ret.append(row)
        return ret
#119. 杨辉三角 II
# 给定一个非负索引 rowIndex，返回「杨辉三角」的第 rowIndex 行。
# 在「杨辉三角」中，每个数是它左上方和右上方的数的和。
# 输入0输出: [1]--输入1输出: [1,1]--#输入3输出: [1,3,3,1]
class Solution(object):#dp二维优化
    def getRow(self, rowIndex):
        res = [[1 for j in range(i+1)] for i in range(rowIndex+1)]
        for i in range(2, rowIndex + 1):
            for j in range(1, i):
                res[i][j] = res[i - 1][j - 1] + res[i - 1][j]
        return res[-1]
#
class Solution(object):#dp一维优化
    def getRow(self, rowIndex):
        res = [1] * (rowIndex + 1)
        for i in range(2, rowIndex + 1):
            for j in range(i - 1, 0, -1):
                res[j] += res[j - 1]
        return res


from typing import List
# 119. 杨辉三角 II
# 给定一个非负索引 k，其中 k ≤ 33，返回杨辉三角的第 k 行。
# 118. 杨辉三角
# 给定一个非负整数 numRows，生成杨辉三角的前 numRows 行。
# 在杨辉三角中，每个数是它左上方和右上方的数的和。
# 示例:
# 输入: 5
# 输出:
# [
#   [1],
#   [1,1],
#   [1,2,1],
#   [1,3,3,1],
#   [1,4,6,4,1]
# ]
class Solution:
    def generate(self, numRows: int) -> List[List[int]]:
        ret = []
        for i in range(numRows):
            row = []
            for j in range(i + 1):
                if j == 0 or j == i:
                    row.append(1)
                else:
                    row.append(ret[i - 1][j] + ret[i-1][j-1])
            ret.append(row)
        return ret
# print(Solution().generate(3))####[1, 2, 1]
class Solution:
    def getRow(self, rowIndex: int) -> List[int]:
        ret = []
        for i in range(rowIndex):####0-1-2
            tmp = [1 for _ in range(i+1)]####[1]*(i+ 1)
            for j in range(i+ 1):
                if j == 0 or j == i:
                    continue
                else:
                    tmp[j] = ret[i-1][j-1] + ret[i-1][j]
            ret.append(tmp)
        print(ret)
        return ret[-1]
print(Solution().getRow(3))####[1, 2, 1]
####动态数据优化
####动态数据优化
####动态数据优化
####动态数据优化
class Solution:
    # [
    #   [1],
    #   [1,1],
    #   [1,2,1],
    #   [1,3,3,1],
    # ]
    def getRow(self, rowIndex: int) -> List[int]:
        rowIndex = rowIndex-1
        ret = [1] * (rowIndex+1)
        for i in range(2, rowIndex+1):####因为前两行一样没必要
            for j in range(i-1, 0, -1):
                ret[j] += ret[j-1]
        return ret
print(Solution().getRow(4))####[1, 2, 1]


# 120三角形最小路径和
# 输入：triangle = [[2],[3,4],[6,5,7],[4,1,8,3]]
# 输出：11
# 解释：如下面简图所示：
# 2
# 3 4
# 6 5 7
# 4 1 8 3
# 自顶向下的最小路径和为 11（即，2 + 3 + 5 + 1 = 11）
class Solution4:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        if not triangle:
            return 0
        m = len(triangle)####4
        n = len(triangle[m-1])####4
        dp = [[0 for _ in range(n)]    for _ in range(m)]####4-4
        dp[0][0] = triangle[0][0]
        ####
        for i in range(1, len(triangle)):
            for j in range(len(triangle[i])):##===================================
                if j == 0:
                    dp[i][j] = triangle[i][j] + dp[i-1][j]
                elif j == len(triangle[i]) - 1:
                    dp[i][j] = triangle[i][j] + dp[i-1][j-1]
                else:
                    dp[i][j] = triangle[i][j] +  min(dp[i-1][j], dp[i-1][j-1])
        print(dp)
        return min(dp[-1])
# [[2],
#  [5, 6],
#  [11, 10, 13],
#  [15, 11, 18, 16]]
grid = [[2],
        [3,4],
        [6,5,7],
        [4,1,8,3]]
print(Solution4().minimumTotal(grid))####11
        #### triangle 作为 dp
        #### triangle 作为 dp
        #### triangle 作为 dp
        #### triangle 作为 dp
        class Solution4:
            def minimumTotal(self, triangle: List[List[int]]) -> int:
                if not triangle:
                    return 0
                ####
                for i in range(1, len(triangle)):####len4=123
                    for j in range(len(triangle[i])):####len2--01
                        if j == 0:
                            triangle[i][j] += triangle[i-1][j]
                        elif j == len(triangle[i]) - 1:
                            triangle[i][j] += triangle[i-1][j-1]
                        else:
                            triangle[i][j] += min(triangle[i -1][j], triangle[i-1][j-1])##===================================
                print(triangle)
                [[2],
                 [5, 6],
                 [11, 10, 13],
                 [15, 11, 18, 16]]
                return min(triangle[-1])
        grid = [[2],
                [3,4],
                [6,5,7],
                [4,1,8,3]]
        print(Solution4().minimumTotal(grid))####11
        ####
        ####
        ####
        ####
        ####反转反转反转反转
        class Solution4:
            def minimumTotal(self, triangle: List[List[int]]) -> int:
                if not triangle:
                    return 0
                n = len(triangle)####4
                ####
                # for row in range(n-2, -1, -1):####4-2--2,1,0
                #     for col in range(0, len(triangle[row])):####row2==len3--012
                #         triangle[row][col] += min(triangle[row+1][col], triangle[row+1][col+1])##===================================
                # print(triangle)
                # return triangle[0][0]
                [[2],
                [3, 4],
                [6, 5, 7],
                [4, 1, 8, 3]]
                #
                [[11],
                 [9, 10],
                 [7, 6, 10],
                 [4, 1, 8, 3]]
                ####
                ####
                ####
                ####
                [[4, 1, 8, 3],
                 [6, 5, 7],
                 [3, 4],
                 [2]]
                #
                [[4, 1, 8, 3],
                 [7, 6, 10],
                 [9, 10],
                 [11]]
                triangle.reverse()
                print(triangle)
                for row in range(1,n):####4-2--2,1,0
                    for col in range(0, len(triangle[row])):####row1==len3--012
                        triangle[row][col] += min(triangle[row-1][col], triangle[row-1][col+1])##===================================
                print(triangle)
                return triangle[-1][-1]####11
        grid = [[2],
                [3,4],
                [6,5,7],
                [4,1,8,3]]
        print(Solution4().minimumTotal(grid))####11
print("##===================================##===================================")
print("##===================================##===================================")
print("##===================================##===================================")
print("##===================================##===================================")




##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
#
##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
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
#
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
def 完全背包完全背包_不限使用次数____xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
print("##是否装满===================================##===================================")
#
#
#
#
print("##几种方法[组合(先物体)+排列(先背包)]所有路径个数===================================##===================================")
# 125====完全背包【不限使用次数】====
print("##====1D")
print("##====1D")
class Solution2:
    def backPackIII(self,m, w, v):
        n = len(w)####4
        if n <= 0 or m <= 0:
            return 0
        # dp = [0    for _ in range(m+1)]
        dp = [1]    +[0 for _ in range(m)]
        for num in range(n):####4物体--组合问题##===================================##===================================
            for j in range(w[num], m+1):
                dp[j] += dp[j-w[num]]##===================================
            print(dp)
            # [1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1]
            # [1, 0, 1, 1, 1, 1, 2, 1, 2, 2, 2]
            # [1, 0, 1, 1, 1, 2, 2, 2, 3, 3, 4]
            # [1, 0, 1, 1, 1, 2, 2, 3, 3, 4, 5]
        print(dp)####[1, 0, 1, 1, 1, 2, 2, 3, 3, 4, 5]----####5组合
        ####
        ####
        print("9999")
        dp = [1]    +[0 for _ in range(m)]
        for j in range(1, m+1):####背包--排列问题##===================================##===================================
            for num in range(n):####len4==[2, 3, 5, 7]
                if j >= w[num]:
                    dp[j] += dp[j - w[num]]##===================================
            print(dp)
            # [1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
            # [1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0]
            # [1, 0, 1, 1, 0, 0, 0, 0, 0, 0, 0]
            # [1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0]
            # [1, 0, 1, 1, 1, 3, 0, 0, 0, 0, 0]
            # [1, 0, 1, 1, 1, 3, 2, 0, 0, 0, 0]
            # [1, 0, 1, 1, 1, 3, 2, 6, 0, 0, 0]
            # [1, 0, 1, 1, 1, 3, 2, 6, 6, 0, 0]
            # [1, 0, 1, 1, 1, 3, 2, 6, 6, 10, 0]
            # [1, 0, 1, 1, 1, 3, 2, 6, 6, 10, 16]
        print(dp)####[1, 0, 1, 1, 1, 3, 2, 6, 6, 10, 16]----####16排列
        return dp[-1]
m = 10
A = [2, 3, 5, 7]
V = [1, 5, 2, 4]
print(Solution2().backPackIII(m, A, V))
print("##====2D")
print("##====2D")
class Solution2:####2D只能为组合问题？？？？##===================================##===================================##===================================##===================================
    def backPackIII(self,m, w, v):
        n = len(w)####4
        if n <= 0 or m <= 0:
            return 0
        # dp = [[0  for j in range(m + 1)]     for i in range(len(w) + 1)]####4+1-8+1
        dp = [[1]+[0  for j in range(m)]     for i in range(len(w) + 1)]####4+1-8+1
        for i in range(1, len(w)+1):####4+1物品####2D只能为组合问题？？？？##===================================##===================================
            for j in range(1, m + 1): ####8+1背包容量
                if (j>=w[i-1]):
                    dp[i][j] = dp[i-1][j] + dp[i][j-w[i-1]]##===================================
                else:
                    dp[i][j] = dp[i-1][j]####必须要
        print(dp)
        # [[1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        #  [1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
        #  [1, 0, 1, 1, 1, 1, 2, 1, 2, 2, 2],
        #  [1, 0, 1, 1, 1, 2, 2, 2, 3, 3, 4],
        #  [1, 0, 1, 1, 1, 2, 2, 3, 3, 4, 5]]
        print("9999")
        ####
        ####
        dp = [[1]+[0  for j in range(m)]     for i in range(len(w) + 1)]####4+1-8+1
        for j in range(1, m + 1):####8+1背包容量####2D只能为组合问题？？？？##===================================##===================================
            for i in range(1, len(w)+1):####4+1物品
                if (j>=w[i-1]):
                    dp[i][j] = dp[i-1][j] + dp[i][j-w[i-1]]##===================================
                else:
                    dp[i][j] = dp[i-1][j]####必须要
        print(dp)
        # [[1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        #  [1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1],
        #  [1, 0, 1, 1, 1, 1, 2, 1, 2, 2, 2],
        #  [1, 0, 1, 1, 1, 2, 2, 2, 3, 3, 4],
        #  [1, 0, 1, 1, 1, 2, 2, 3, 3, 4, 5]]
        return dp[-1][-1]####2
m = 10
A = [2, 3, 5, 7]
V = [1, 5, 2, 4]
print(Solution2().backPackIII(m, A, V))


print("##max最大奖励===================================##===================================")
# 先遍历物品，再遍历背包----组合
def test_complete_pack1():
    weight = [1, 3, 4]
    value = [15, 20, 30]
    bag_weight = 4
    dp = [0] * (bag_weight + 1)
    for i in range(len(weight)):
        for j in range(weight[i], bag_weight + 1):
            dp[j] = max(dp[j], dp[j - weight[i]] + value[i])
    print(dp[bag_weight])
# 先遍历背包，再遍历物品----排列
def test_complete_pack2():
    weight = [1, 3, 4]
    value = [15, 20, 30]
    bag_weight = 4
    dp = [0] * (bag_weight + 1)
    for j in range(bag_weight + 1):
        for i in range(len(weight)):
            if j >= weight[i]:
                dp[j] = max(dp[j], dp[j-weight[i]] + value[i])
    print(dp[bag_weight])
# if __name__ == '__main__':
#     test_complete_pack1()
#     test_complete_pack2()
# 125====完全背包【不限使用次数】====最大奖励#--------
# 输入: m = 10, A = [2, 3, 5, 7], V = [1, 5, 2, 4]
# 输出: 15
# 有 n 个物品和一个大小为 m 的背包. 给定数组 A 表示每个物品的大小和数组 V 表示每个物品的价值.物品是不限使用次数的问最多能装入背包的总价值是多大?
print("##====1D")
print("##====1D")
class Solution2:
    def backPackIII(self,m, w, v):
        n = len(w)####4
        if n <= 0 or m <= 0:
            return 0
        dp = [0    for _ in range(m+1)]####背包
        for num in range(n):####4物品##===================================##===================================
            for j in range(w[num], m+1):####背包##===================================##===================================
                dp[j] = max(dp[j], dp[j-w[num]] + v[num])##===================================
            print(dp)
            # [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5]
            # [0, 0, 1, 5, 5, 6, 10, 10, 11, 15, 15]
            # [0, 0, 1, 5, 5, 6, 10, 10, 11, 15, 15]
            # [0, 0, 1, 5, 5, 6, 10, 10, 11, 15, 15]
        print(dp)####[0, 0, 1, 5, 5, 6, 10, 10, 11, 15, 15]
        print("9999")
        ####
        ####
        dp = [0    for _ in range(m+1)]####背包
        for i in range(1, m+1):####背包##===================================##===================================
            for num in range(n):####4物品####len4==[2, 3, 5, 7]##===================================##===================================
                if i >= w[num]:
                    a=dp[i-w[num]]
                    dp[i] = max(dp[i],    dp[i-w[num]]  +v[num])##===================================
            print(dp)
            # [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
            # [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0]
            # [0, 0, 1, 5, 0, 0, 0, 0, 0, 0, 0]
            # [0, 0, 1, 5, 5, 0, 0, 0, 0, 0, 0]
            # [0, 0, 1, 5, 5, 6, 0, 0, 0, 0, 0]
            # [0, 0, 1, 5, 5, 6, 10, 0, 0, 0, 0]
            # [0, 0, 1, 5, 5, 6, 10, 10, 0, 0, 0]
            # [0, 0, 1, 5, 5, 6, 10, 10, 11, 0, 0]
            # [0, 0, 1, 5, 5, 6, 10, 10, 11, 15, 0]
            # [0, 0, 1, 5, 5, 6, 10, 10, 11, 15, 15]
        print(dp)####[0, 0, 1, 5, 5, 6, 10, 10, 11, 15, 15]
        ####
        # n = dict(zip(A, V))
        # for j in range(1, m+1):
        #     for num in list(n.keys()):####len4==[2, 3, 5, 7]
        #         if j >= num:
        #             dp[j] = max(dp[j],    dp[j-num]+n[num])
        #     print(dp)
        # print(dp)####[0, 0, 1, 5, 5, 6, 10, 10, 11, 15, 15]
        return dp[-1]
m = 10
A = [2, 3, 5, 7]
V = [1, 5, 2, 4]
print(Solution2().backPackIII(m, A, V))####15
print("##====2D")
print("##====2D代码一样的，？？？？")##背包01[限制使用次数]----？？？？与代码一样的
class Solution2:
    def backPackII(self, m, w, v):  ####c==10  ####[2, 3, 5, 7]  ####[1, 5, 2, 4]
        # dp = [[0] * (m + 1)     for i in range(len(w) + 1)]  # 动态规划矩阵
        dp = [[0  for j in range(m + 1)]     for i in range(len(w) + 1)]####4+1-8+1
        for i in range(1, len(w)+1):####4物品####4+1
            for j in range(1, m+1):####背包####8+1
                if (j>=w[i-1]):
                    dp[i][j] = max(dp[i][j],    dp[i-1][j],        dp[i][j-w[i-1]]  +v[i-1])##===================================
                else:
                    dp[i][j] = dp[i-1][j]####这一步没有也可以，因为用不到了。
        print(dp)
        print("9999")
        # [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        #  [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5],
        #  [0, 0, 1, 5, 5, 6, 10, 10, 11, 15, 15],
        #  [0, 0, 1, 5, 5, 6, 10, 10, 11, 15, 15],
        #  [0, 0, 1, 5, 5, 6, 10, 10, 11, 15, 15]]
        ####
        ####
        dp = [[0  for j in range(m + 1)]     for i in range(len(w) + 1)]####4+1-8+1
        for j in range(1, m + 1):####背包####8+1
            for i in range(1, len(w)+1):####4物品####4+1
                if (j>=w[i-1]):
                    dp[i][j] = max(dp[i][j],    dp[i-1][j],        dp[i][j-w[i-1]]  +v[i-1])##===================================
                else:
                    dp[i][j] = dp[i-1][j]####这一步没有也可以，因为用不到了。
        print(dp)
        # [[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
        #  [0, 0, 1, 1, 2, 2, 3, 3, 4, 4, 5],
        #  [0, 0, 1, 5, 5, 6, 10, 10, 11, 15, 15],
        #  [0, 0, 1, 5, 5, 6, 10, 10, 11, 15, 15],
        #  [0, 0, 1, 5, 5, 6, 10, 10, 11, 15, 15]]
        return dp[-1][-1]####15
m = 10
A = [2, 3, 5, 7]
V = [1, 5, 2, 4]
print(Solution2().backPackII(m, A, V))####15


print("##min最小代价===================================##===================================")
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
print("##===================================##===================================")
print("##===================================##===================================")
print("##===================================##===================================")
print("##===================================##===================================")
def 爬楼梯____排列大xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
#509. 斐波那契数
class Solution:
    def fib(self, n: int) -> int:
        if n < 2:
            return n
        a, b, c = 0, 1, 0
        for i in range(1, n):
            c = a + b
            a, b = b, c
        return c
    class Solution:
        def fib(self, n: int) -> int:
            MOD = 10 ** 9 + 7
            if n < 2:
                return n
            p, q, r = 0, 0, 1
            for i in range(2, n + 1):
                p = q
                q = r
                r = (p + q) % MOD
            return r
# 递归实现
class Solution:
    def fib(self, n: int) -> int:
        if n < 2:
            return n
        return self.fib(n - 1) + self.fib(n - 2)


#70. 爬楼梯
# class Solution(object):
#     def climbStairs(self, n):
#         current = [0] * (n + 1)
#         current[0] = 1
#         current[1] = 1
#         for i in range(2, n + 1):
#             current[i] = current[i - 1] + current[i - 2]
#         return current[n]
# sl = Solution()
# print(sl.climbStairs(3))
# #
# def fib(n):
#     a,b=1,1
#     c =0
#     for i in range(2,n):
#         c = a + b
#         a = b
#         b = c
#     return c
#
class Solution:
    def climbStairs(self, n: int) -> int:
        # dp[i]表示爬到第i级楼梯的种数， (1, 2) (2, 1)是两种不同的类型
        dp = [0] * (n + 1)
        dp[0] = 1
        for i in range(n+1):
            for j in range(1, 3):##===================================
                if i>=j:
                    dp[i] += dp[i-j]
        return dp[-1]
class Solution:
    def climbStairs(self, n: int) -> int:
        dp = [0] * (n + 1)
        dp[0] = 1
        m = 2
        # 遍历背包
        for j in range(n + 1):
            # 遍历物品
            for step in range(1, m + 1):##===================================
                if j >= step:
                    dp[j] += dp[j - step]
        return dp[n]
print("##max奖励步数===================================##===================================")
#
#
print("##max奖励步数===================================##===================================")
#746. 使用最小花费爬楼梯
# 数组的每个下标作为一个阶梯，第 i 个阶梯对应着一个非负数的体力花费值 cost[i]（下标从 0 开始）。
# class Solution:
#     def minCostClimbingStairs(self, cost: List[int]) -> int:
#         dp = [0] * (len(cost))
#         dp[0] = cost[0]
#         dp[1] = cost[1]
#         for i in range(2, len(cost)):
#             dp[i] = min(dp[i - 1], dp[i - 2]) + cost[i]
#         return min(dp[len(cost) - 1], dp[len(cost) - 2])
# class Solution:
#     def minCostClimbingStairs(self, cost: List[int]) -> int:
#         dp0 = cost[0]
#         dp1 = cost[1]
#         for i in range(2, len(cost)):
#             dpi = min(dp0, dp1) + cost[i]
#             dp0 = dp1
#             dp1 = dpi
#         return min(dp0, dp1)
class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        dp = [0] * (len(cost))
        dp[0] = cost[0]
        for i in range(1, len(cost)):
            for j in range(1, 3):##===================================
                if i>=j:
                    dp[i] = min(dp[i - 1], dp[i - 2]) + cost[i]
        return min(dp[len(cost) - 1], dp[len(cost) - 2])
print("##===================================##===================================")
print("##===================================##===================================")
print("##===================================##===================================")
print("##===================================##===================================")
def 组合总和Ⅳ____排列大xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
#377. 组合总和 Ⅳ----#排列大----先背包后物体
class Solution:
    def combinationSum4(self, nums, target):
        dp = [0] * (target + 1)
        dp[0] = 1
        for i in range(1, target+1):
            for j in nums:
                if i >= j:
                    dp[i] += dp[i - j]
        return dp[-1]



def 组合总和Ⅳ____组合小xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
#377. 组合总和 Ⅳ----#组合小----先物体后背包
class Solution:
    def combinationSum4(self, nums, target):
        pass



print("##===================================##===================================")
print("##===================================##===================================")
print("##===================================##===================================")
print("##===================================##===================================")
def 零钱硬币____组合小xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
print("##是否装满===================================##===================================")
#
#
print("##个数===================================##===================================")
####先遍历物品，组合问题
####先遍历物品，组合问题
####先遍历物品，组合问题
####先遍历物品，组合问题
class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        dp = [0]*(amount + 1)
        dp[0] = 1
        # dp = [1] + [0] * (amount)
        for i in range(len(coins)):#先遍历物品，组合问题##===================================##===================================
            for j in range(coins[i], amount + 1):#遍历背包
                dp[j] += dp[j - coins[i]]##===================================
        return dp[amount]
# 518硬币组合数
def coinChange(coins, amount):####https://blog.csdn.net/u014160286/article/details/80261440
     coins.sort()####[1,2,5]#给硬币从小到大排序
     dp = [1] + [0] * (amount)####len12
     for num in coins:####[1,2,5]####先遍历物品，组合问题11个少----##===================================##===================================
         for i in range(num, amount + 1):
            dp[i] += dp[i-num]##===================================
         # print(dp)
     # print(dp)####[1, 1, 2, 2, 3, 4, 5, 6, 7, 8, 10, 11]
     return dp[amount]
print(coinChange([1,2,5],11))####11
####
####
####先遍历容量，排序问题
####先遍历容量，排序问题
####先遍历容量，排序问题
####先遍历容量，排序问题
def coinChange(coins, amount):####https://blog.csdn.net/u014160286/article/details/80261440
     coins.sort()####[1,2,5]#给硬币从小到大排序
     dp = [1] + [0] * (amount)####len12
     for i in range(1, amount+1):####先遍历背包，排序问题218个这么多吗----##===================================##===================================
         for num in coins:####[1,2,5]
              if i>=num:
                  dp[i] += dp[i-num]##===================================
         # print(dp)
     # print(dp)####[1, 1, 2, 3, 5, 9, 15, 26, 44, 75, 128, 218]
     return dp[amount]
print(coinChange([1,2,5],11))####218
print("9999")


print("##max奖励步数===================================##===================================")
# 322零钱兑换----最大步数
def coinChange(coins, amount):####https://blog.csdn.net/u014160286/article/details/80261440
     coins.sort()####[1,2,5]#给硬币从小到大排序
     # dp = [0] + [amount + 1] * amount  ####len12##===================================##===================================
     dp = [0] * (amount+1)####len12##===================================##===================================
     for num in coins:####[1,2,5]
         for i in range(num, amount+1):
            dp[i]=max(dp[i],    dp[i-num]+1)####max##===================================
     print(dp)####[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
     ####
     ####
     # for i in range(1, amount+1):
     #     for num in coins:####[1,2,5]
     #          if i>=num:
     #              dp[i]=max(dp[i],    dp[i-num]+1)####max##===================================
     # print(dp)[0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
     return dp[amount]
print(coinChange([1,2,5],11))####11
print("##min奖励步数===================================##===================================")
# 322零钱兑换----最小步数
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        dp = [amount+1] * (amount + 1)
        dp[0] = 0
        for coin in coins:#遍历物品====组合
            for j in range(coin, amount + 1):#遍历背包
                dp[j] = min(dp[j], dp[j - coin] + 1)
        return dp[amount] if dp[amount] < amount + 1 else -1
    def coinChange1(self, coins: List[int], amount: int) -> int:
        dp = [amount+1] * (amount + 1)
        dp[0] = 0
        for j in range(1, amount + 1):#遍历背包====排序
            for coin in coins:#遍历物品
                if j >= coin:
                    dp[j] = min(dp[j], dp[j-coin] + 1)
        return dp[amount] if dp[amount] < amount + 1 else -1
# def coinChange(coins, amount):####https://blog.csdn.net/u014160286/article/details/80261440
#  coins.sort()####[1,2,5]#给硬币从小到大排序
#  dp = [0] + [amount + 1] * amount####len12
#  #  dp = {0:0}#生成字典dp，并且当总金额为0时，最少硬币个数为0##===================================##===================================
#  # for num in coins:####[1,2,5]
#  #    for i in range(num, amount + 1):
#  #              dp[i]=min(dp[i],    dp[i-num]+1)####min##===================================
#  # print(dp)####[0, 1, 1, 2, 2, 1, 2, 2, 3, 3, 2, 3]
#  ####
#  ####
#  for i in range(1, amount+1):
#      #      dp[i] = amount + 1 #因为硬币个数不可能大于amount，所以赋值amount + 1便于比较##===================================##===================================
#      for num in coins:####[1,2,5]
#           if i>=num:
#               dp[i]=min(dp[i],    dp[i-num]+1)####min##===================================
#  # print(dp)####[0, 1, 1, 2, 2, 1, 2, 2, 3, 3, 2, 3]
#  return dp[amount]
# print(coinChange([1, 2, 5], 11))  ####3
#  # if dp[amount] == amount + 1: #当最小硬币个数为初始值时，代表不存在硬币组合能构成此金额
#  #      return -1
#  # else:
#  #      return dp[amount]
# print(coinChange([1,2,5],11))####3
print("##===================================##===================================")
print("##===================================##===================================")
print("##===================================##===================================")
print("##===================================##===================================")
def 零钱兑换min奖励个数____完全平方数min____丑数II____xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
print("完全平方数min==零钱兑换min奖励个数##====")
print("完全平方数min==零钱兑换min奖励个数##====")
#279完全平方数min==零钱兑换min个数
                class Solution:
                    def numSquares(self, n: int) -> int:
                        nums = [i*i for i in range(1, int(n**0.5)+1)]####[1, 4, 9]
                        # f = [0] + [float('inf')]*n####len13
                        # for num in nums:####[1, 4, 9]
                        #     for i in range(num, n+1):
                        #         f[i] = min(f[i],    f[i-num]+1)####min##===================================
                        # print(f)####[0, 1, 2, 3, 1, 2, 3, 4, 2, 1, 2, 3, 3]
                        ####
                        ####
                        f = [0] + [n+1]*n####len13
                        for i in range(1, n+1):
                            for num in nums:####[1, 4, 9]
                                if i >= num:
                                    f[i] = min(f[i],    f[i-num]+1)####min##===================================
                        print(f)####[0, 1, 2, 3, 1, 2, 3, 4, 2, 1, 2, 3, 3]
                        return f[-1]
                print(Solution().numSquares(12))####3
class Solution:
    def numSquares1(self, n: int) -> int:#先遍历物品, 再遍历背包
        nums = [i ** 2 for i in range(1, n + 1) if i ** 2 <= n]
        dp = [10 ** 4] * (n + 1)
        dp[0] = 0
        for num in nums:#遍历物品
            for j in range(num, n + 1):#遍历背包
                dp[j] = min(dp[j], dp[j - num] + 1)
        return dp[n]
    ####
    ####
    def numSquares(self, n: int) -> int:#先遍历背包, 再遍历物品
        nums = [i ** 2 for i in range(1, n + 1) if i ** 2 <= n]
        dp = [10 ** 4] * (n + 1)
        dp[0] = 0
        for j in range(1, n + 1):#遍历背包
            for num in nums:#遍历物品
                if j >= num:
                    dp[j] = min(dp[j], dp[j - num] + 1)
        return dp[n]
print("丑数II##====零钱兑换min奖励个数##====")
print("丑数II##====零钱兑换min奖励个数##====")
#264. 丑数 II
####整除
# 给你一个整数 n ，请你找出并返回第 n 个 丑数 。
# 丑数 就是只包含质因数 2、3 和/或 5 的正整数。
# 示例 1：
# 输入：n = 10
# 输出：12
# 解释：[1, 2, 3, 4, 5, 6, 8, 9, 10, 12] 是由前 10 个丑数组成的序列。
# 复杂度分析
# # 时间复杂度：上述两段代码时间复杂度相同，均为O(N);
# # 空间复杂度：上述两段代码空间复杂度相同，均为O(N);
####
# 第1个丑数: 1
# 第2个丑数：min(1*2, 1*3, 1*5) = 1*2=2
# 第3个丑数: min(2*2, 1*3, 1*5)  = 1*3 = 3
# 对于*2的数而言，只能是2*2，因为1*2已经用过了；
# 对于*3的数而言，只能是1*3，因为1*3还没有用，它一定小于2*3；
# 对于*5的数而言，只能是1*5,  因为1*5还没有用，它一定小于2*5
####
# 由此可得递推公式：
# res[n] = min(res[two]*2, res[three]*3, res[five]*5)
# 其中, 刚开始时two = trhree = five = 0.
# 后来，每被min选中1次，对应的索引就加1.
# 比如，第2个丑数是乘的2，则two += 1 ;
# 第3个丑数是乘的3，则three += 1 ;
# 依次类推，即可完成代码。
class Solution:
    def nthUglyNumber(self, n: int) -> int:
        dp = [1] * n####[1, 2, 3, 4, 5, 6, 8, 9, 10, 12]
        two = 0
        three = 0
        five = 0
        for i in range(1,n):
            dp[i] = min(dp[two]*2,##===================================
                        dp[three]*3,
                        dp[five]*5)
            if dp[i] == dp[two]*2:
                two = two + 1
            if dp[i] == dp[three]*3:
                three = three + 1
            if dp[i] == dp[five]*5:
                five = five + 1
        print(dp)####[1, 2, 3, 4, 5, 6, 8, 9, 10, 12]
        return dp[-1]
# print(Solution().nthUglyNumber(10))####12


print("##===================================##===================================")
print("##===================================##===================================")
print("##===================================##===================================")
print("##===================================##===================================")
#
print("##===================================##===================================")
print("##===================================##===================================")
print("##===================================##===================================")
print("##===================================##===================================")
def 整数拆分____单词拆分____跳跃游戏__跳跃游戏2______xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
#343. 整数拆分--是否
#
#
print("##====")
print("##====")
# # 343. 整数拆分----拆分路径个数----
# # 把5拆分成若干无序正整数的和（若干可以包含1），请问有多少种拆分方法？
# class Solution:
#     def integerBreak(self, n: int) -> int:
#         if n < 0:
#             return 0
#         dp = [1] + [0]*n
#         ####
#         # for num in range(1, n+1):
#         #     for i in range(num, n+1):
#         #         dp[i] += dp[i-num]
#         ####
#         for i in range(1, n+1):#
#             for j in range(i, n+1):
#                 dp[j] += dp[j-i]
#         print(dp)####[1, 1, 2, 3, 5, 7]
#         return dp[-1]
# print(Solution().integerBreak(5))####7
# # 变化1.将正整数n无序拆分成最大数为m的拆分方案个数，要求所有拆分方案不重复。
# # 变化2.将正整数n拆分成k份，每份不为空，不考虑顺序，求划分的种类。
print("##====")
print("##====")
#343. 整数拆分--和最大化
#
#343. 整数拆分--乘积最大化----dp[i] = max(dp[i], max((i - j) * j, dp[i - j] * j));
#给定一个正整数 n，将其拆分为至少两个正整数的和，并使这些整数的乘积最大化。 返回你可以获得的最大乘积。
# 输入: 10
# 输出: 36
# 解释: 10 = 3 + 3 + 4, 3 × 3 × 4 = 36。
# 其实可以从1遍历j，然后有两种渠道得到dp[i].
# 一个是j * (i - j) 直接相乘。
# 一个是j * dp[i - j]，相当于是拆分(i - j)，对这个拆分不理解的话，可以回想dp数组的定义。
#
# 那有同学问了，j怎么就不拆分呢？
# j是从1开始遍历，拆分j的情况，在遍历j的过程中其实都计算过了。那么从1遍历j，比较(i - j) * j和dp[i - j] * j 取最大的。
# 也可以这么理解，
# j * (i - j) 是单纯的把整数拆分为两个数相乘，
# 而j * dp[i - j]是拆分成两个以及两个以上的个数相乘。
# 如果定义dp[i - j] * dp[j] 也是默认将一个数强制拆成4份以及4份以上了。
# #
# 所以递推公式：dp[i] = max({dp[i], (i - j) * j, dp[i - j] * j});
# 那么在取最大值的时候，为什么还要比较dp[i]呢？因为在递推公式推导的过程中，每次计算dp[i]，取最大的而已。
class Solution:
    def integerBreak(self, n: int) -> int:
        if n == 1:
            return 1
        dp = [0]*(n+1)
        ####
        for i in range(2, n+1):
            for j in range(1, i):
                dp[i] = max(dp[i],     j*(i-j), dp[i-j]*j)##===================================
        print(dp)####[0, 0, 1, 2, 4, 6, 9, 12, 18, 27, 36]
        return dp[n]
# print(Solution().integerBreak(10))####36
# #D网站版本
# class Solution:
#     def integerBreak(self, n: int) -> int:
#         dp = [0]*(n+1)
#         dp[2] = 1
#         ####
#         for i in range(3, n + 1):##===================================
#             # 假设对正整数 i 拆分出的第一个正整数是 j（1 <= j < i），则有以下两种方案：
#             # 1) 将 i 拆分成 j 和 i−j 的和，且 i−j 不再拆分成多个正整数，此时的乘积是 j * (i-j)
#             # 2) 将 i 拆分成 j 和 i−j 的和，且 i−j 继续拆分成多个正整数，此时的乘积是 j * dp[i-j]
#             for j in range(1, i-1):##===================================
#                 dp[i] = max(dp[i],     j*(i-j), j*dp[i-j])##===================================
#         return dp[n]
print("##===================================##===================================")
print("##===================================##===================================")
print("##===================================##===================================")
print("##===================================##===================================")
# 139.单词拆分--是否--
from typing import List
# 给定一个非空字符串 s 和一个包含非空单词的列表 wordDict，判定 s 是否可以被空格拆分为一个或多个在字典中出现的单词。
# 说明：
# 拆分时可以重复使用字典中的单词。
# 你可以假设字典中没有重复的单词。
# 示例 1：
# 输入: s = "leetcode", wordDict = ["leet", "code"]
# 输出: true
# 解释: 返回 true 因为 "leetcode" 可以被拆分成 "leet code"。
class Solution:##===================================
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        '''排列'''
        dp = [False]*(len(s) + 1)
        dp[0] = True
        for j in range(1, len(s) + 1):#遍历背包----排序
            for word in wordDict:#遍历单词
                if j >= len(word):
                    dp[j] = dp[j]    or (dp[j-len(word)] and word == s[j-len(word):j])
        return dp[len(s)]
class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        if len(s) == 0 or not wordDict:#max_stride = max([len(x) for x in wordDict])
            return False
        #         # 将list变为set
        #         wordset = set(wordDict)
        dp = [False]* (len(s)+1)
        dp[0] = True
        for i in range(len(s)+1):####+1
            for j in range(i):####i-max_stride
                if dp[j]    and s[j:i] in wordDict:##===================================
                    dp[i] = True
                    # break#有无均可##===================================##===================================
            print(dp)
            # [1, 0, 0, 0, 0, 0, 0, 0, 0]
            # [1, 0, 0, 0, 0, 0, 0, 0, 0]
            # [1, 0, 0, 0, 0, 0, 0, 0, 0]
            # [1, 0, 0, 0, 0, 0, 0, 0, 0]
            # [1, 0, 0, 0, 1, 0, 0, 0, 0]
            # [1, 0, 0, 0, 1, 0, 0, 0, 0]
            # [1, 0, 0, 0, 1, 0, 0, 0, 0]
            # [1, 0, 0, 0, 1, 0, 0, 0, 0]
            # [1, 0, 0, 0, 1, 0, 0, 0, 1]
        return dp[-1]
# 回溯算法：分割回文串 (opens new window)：是枚举分割后的所有子串，判断是否回文。##===================================
# 本道是枚举分割所有字符串，判断是否在字典里出现过。##===================================
# 本题和我们之前讲解回溯专题的回溯算法：分割回文串 (opens new window)非常像，所以也给出了对应的回溯解法。
# 稍加分析，便可知道本题是完全背包，而且
# 能否组成背包，所以遍历顺序两层for循环谁先谁后都可以！但因为分割子串的特殊性，遍历背包在外更方便一些。
s = "leetcode"
wordDict = ["leet", "code"]
print(Solution().wordBreak(s, wordDict))




# # 140. 单词拆分 II        ########https://blog.csdn.net/weixin_42771166/article/details/85567953
# 给定一个非空字符串 s 和一个包含非空单词列表的字典 wordDict，在字符串中增加空格来构建一个句子，使得句子中所有的单词都在词典中。返回所有这些可能的句子。
# 说明：
# 分隔时可以重复使用字典中的单词。
# 你可以假设字典中没有重复的单词。
# 示例 1：
# 输入:
# s = "catsanddog"
# wordDict = ["cat", "cats", "and", "sand", "dog"]
# 输出:
# [
#   "cats and dog",
#   "cat sand dog"
# ]
# 示例 2：
# 输入:
# s = "pineapplepenapple"
# wordDict = ["apple", "pen", "applepen", "pine", "pineapple"]
# 输出:
# [
#   "pine apple pen apple",
#   "pineapple pen apple",
#   "pine applepen apple"
# ]
# 解释: 注意你可以重复使用字典中的单词。
#140. 单词拆分 II
# 给定一个字符串 s 和一个字符串字典 wordDict ，在字符串 s 中增加空格来构建一个句子，
# 使得句子中所有的单词都在词典中。以任意顺序 返回所有这些可能的句子。
# 注意：词典中的同一个单词可能在分段中被重复使用多次。
# 输入:s = "catsanddog", wordDict = ["cat","cats","and","sand","dog"]
# 输出:["cats and dog","cat sand dog"]
# 输入:s = "pineapplepenapple", wordDict = ["apple","pen","applepen","pine","pineapple"]
# 输出:["pine apple pen apple","pineapple pen apple","pine applepen apple"]
# 解释: 注意你可以重复使用字典中的单词。
# 输入:s = "catsandog", wordDict = ["cats","dog","sand","and","cat"]
# 输出:[]
class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        ans=[]
        def dfs(s,lst):
            if not s:
                return ans.append(lst[:])
            n=len(s)
            for i in range(n+1):
                if s[:i] in wordDict:
                    dfs(s[i:], lst+[s[:i]])##===================================
        dfs(s,[])##===================================
        #
        f=[]
        for i in ans:
            e=' '.join(i)
            f.append(e)
        return f
class Solution:
    # 带备忘录的记忆化搜索
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        res = []
        memo = [1] * (len(s) + 1)
        wordDict = set(wordDict)
        def dfs(wordDict, temp, pos):
            num = len(res)#回溯前先记下答案中有多少个元素
            if pos == len(s):
                return res.append(" ".join(temp))
            for i in range(pos, len(s) + 1):
                if memo[i]  and s[pos:i] in wordDict:#备忘录判断条件
                    temp.append(s[pos:i])
                    dfs(wordDict, temp, i)##===================================
                    temp.pop()
            #答案中的元素没有增加，说明s[pos:]不能分割，修改备忘录
            memo[pos] = 1 if len(res) > num  else 0
        dfs(wordDict, [], 0)##===================================
        return res
                        class Solution:
                            def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
                                n = len(s)
                                length = 0 # 字典中最长的单词的长度
                                for t in wordDict:
                                    length = max(length, len(t))
                                wordDict = set(wordDict)
                                #
                                dp = [False] * (n + 1) # 记录前i个字符是否了拆分
                                dp[0] = True
                                pos = [[] for _ in range(n + 1)] # 记录前i个字符的状态来源
                                for i in range(1, n+1):
                                    for j in range(i, i-length, -1):
                                        if j > 0 and s[j-1:i] in wordDict:
                                            if dp[j-1]: # 前j个字符可拆分且第j个字符到第i个字符在字典中
                                                dp[i] = True # 说明前j个可拆分
                                                pos[i].append(j - 1) # 添加一条状态转移记录
                                if not dp[n]: # 无法拆分
                                    return []
                                #
                                res = []
                                def dfs(start, path: str): # 深度遍历所有结果
                                    if start == 0: # 结束条件
                                        res.append(path[:-1])
                                    else:
                                        for t in pos[start]:
                                            dfs(t, s[t:start] + ' ' + path) # 将每一种情况添加到path中
                                dfs(n, '')
                                return res
print("##===================================##===================================")
print("##===================================##===================================")
print("##===================================##===================================")
print("##===================================##===================================")
#55. 跳跃游戏====分词能否
# 给定一个非负整数数组 nums ，你最初位于数组的 第一个下标 。
# 数组中的每个元素代表你在该位置可以跳跃的最大长度。##===================================
# 判断你是否能够到达最后一个下标。
# 示例 1：
# 输入：nums = [2,3,1,1,4]
# 输出：true
# 解释：可以先跳 1 步，从下标 0 到达下标 1, 然后再从下标 1 跳 3 步到达最后一个下标。
class Solution:
    def canJump(self, nums) :
        max_i = 0       #初始化当前能到达最远的位置
        for i, jump in enumerate(nums):   #i为当前位置，jump是当前位置的跳数
            if max_i>=i and i+jump>max_i:  #如果当前位置能到达，并且当前位置+跳数>最远位置
                max_i = i+jump  #更新最远能到达位置
        return max_i>=i

class Solution:
    def canJump(self, nums: List[int]) -> bool:
        length = len(nums)####5
        dp = [0] * length
        dp[0] = 1####[1, 0, 0, 0, 0]
        ####
        # 循环每一个位置，外层j循环，内层循环，只要前面的每一个位置均为True,
        # 同时需要判断前面是否存在大于当前节点的i + A[i] >= j(说明之前就已经存在可以跳过当前节点)
        for i in range(length):
            # 判断前面是否存在可以跳到当前位置j
            for j in range(i):
                if (dp[j] == 1)    and (j + nums[j])  >= i:####>= i:
                    dp[i] = 1
                    break
            print(dp)
        [1, 0, 0, 0, 0]
        [1, 0, 0, 0, 0]
        [1, 0, 1, 0, 0]
        [1, 0, 1, 1, 0]
        [1, 0, 1, 1, 1]
        return dp[length-1]==1
print(Solution().canJump([2,3,1,1,4]))####True  ----#####print(Solution().canJump([3,2,1,0,4]))####F
####error和分词无法统一
####error和分词无法统一
####error和分词无法统一
####error和分词无法统一
# class Solution:
#     def canJump(self, nums: List[int]) -> bool:
#         length = len(nums)####5
#         dp = [0] * (length+1)
#         dp[0] = 1####[1, 0, 0, 0, 0, 0]
#         ####
#         # 循环每一个位置，外层j循环，内层循环，只要前面的每一个位置均为True,
#         同时需要判断前面是否存在大于当前节点的i + A[i] >= j(说明之前就已经存在可以跳过当前节点)
#         for i in range(length+1):
#             for j in range(i):
#                 if (dp[j+1] == 1)    and (j+1 + nums[j])  == i:
#                     dp[i] = 1
#                     # break
#             print(dp)
#         [1, 0, 0, 0, 0, 0]
#         [1, 0, 0, 0, 0, 0]
#         [1, 0, 1, 0, 0, 0]
#         [1, 0, 1, 1, 0, 0]
#         [1, 0, 1, 1, 1, 0]
#         [1, 0, 1, 1, 1, 0]
#         return dp[-1]==1
# print(Solution().canJump([2,3,1,1,4]))####True  ----#####print(Solution().canJump([3,2,1,0,4]))####F
#
#
#55. 跳跃游戏====路径总数--是多少呀
#
#
#
#
# #45. 跳跃游戏II----最少的跳跃次数
# 给定一个非负整数数组，你最初位于数组的第一个位置。
# 数组中的每个元素代表你在该位置可以跳跃的最大长度，你的目标是使用最少的跳跃次数到达数组的最后一个位置。
# 假设你总是可以到达数组的最后一个位置。
# 示例 1:
# 输入: [2,3,1,1,4]
# 输出: 2
# 解释: 跳到最后一个位置的最小跳跃数是 2。
#       从下标为 0 跳到下标为 1 的位置，跳 1 步，然后跳 3 步到达数组的最后一个位置。
class Solution:
    def jump(self, nums):
        length = len(nums)####5
        dp = [0] + [float('inf')]*(length-1)####//dp[i] 为到达 i 位置的最小跳数
        for i in range(length):
            for j in range(i):
                if (j + nums[j]  >=i):
                    dp[i] = min(dp[i],  dp[j] + 1)
            print(dp)
        # [0, inf, inf, inf, inf]
        # [0, 1, inf, inf, inf]
        # [0, 1, 1, inf, inf]
        # [0, 1, 1, 2, inf]
        # [0, 1, 1, 2, 2]
        return dp[-1]
print(Solution().jump([2,3,1,1,4]))####2
####
# class Solution:
#     def jump(self, grid) -> int:
#         m = len(grid)
#         dp = [[float('inf') for i in range(m)] for j in range(m)]  ####4+1-10+1 ####        dp = [[0].extend([float('inf')]*(m-1))]]*m
#         # dp = [[0].extend([float('inf')]*(m-1)) for j in range(m)]  ####4+1-10+1 ####        dp = [[0].extend([float('inf')]*(m-1))]]*m
#         dp = [[1,      1,      1,     100, 100],
#               [1,      100,    100,   100, 100],
#               [1,      100,    100,   100, 100],
#               [100,    100,    100,   100, 100],
#               [100,    100,    100,   100, 100]]
#         # dp[0][0] = 1
#         # for j in range(1, m):
#         #     dp[0][j] = dp[0][j-1] + grid[0][j]
#         # for i in range(1, m):
#         #     dp[i][0] = dp[i-1][0] + grid[i][0]
#         print(dp)
#         # ##===================================
#         for i in range(1,m):
#             for j in range(1,m):
#                 if grid[i] + j >= i:
#                   dp[i][j] = 1    +min(dp[i][j],    dp[i-j][j])##===================================
#         print(dp)
#         return dp[-1][-1]
# print(Solution().jump([2,3,1,1,4]))####2
print("##===================================##===================================")

####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
def 不同的二叉搜索树__其他dp____xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
# 96.不同的二叉搜索树
# 力扣题目链接(opens new window)
# 给定一个整数 n，求以 1 ... n 为节点组成的二叉搜索树有多少种？
class Solution:
    def numTrees(self, n: int) -> int:
        dp = [0] * (n + 1)  # 创建一个长度为n+1的数组，初始化为0
        dp[0] = 1  # 当n为0时，只有一种情况，即空树，所以dp[0] = 1
        for i in range(1, n + 1):  # 遍历从1到n的每个数字
            for j in range(1, i + 1):  # 对于每个数字i，计算以i为根节点的二叉搜索树的数量
                dp[i] += dp[j - 1] * dp[i - j]  # 利用动态规划的思想，累加左子树和右子树的组合数量
        return dp[n]  # 返回以1到n为节点的二叉搜索树的总数量
        # class Solution:##===================================
        #     def numTrees(self, n: int) -> int:
        #         dp = [0] * (n + 1)
        #         dp[0], dp[1] = 1, 1
        #         for i in range(2, n+1):
        #             for j in range(1, i+1):
        #                 dp[i] += dp[j-1] * dp[i-j]
        #         return dp[-1]


1220统计元音字母序列的数目
给你一个整数 n，请你帮忙统计一下我们可以按下述规则形成多少个长度为 n 的字符串：
字符串中的每个字符都应当是小写元音字母（'a', 'e', 'i', 'o', 'u'）
每个元音 'a' 后面都只能跟着 'e'
每个元音 'e' 后面只能跟着 'a' 或者是 'i'
每个元音 'i' 后面 不能 再跟着另一个 'i'
每个元音 'o' 后面只能跟着 'i' 或者是 'u'
每个元音 'u' 后面只能跟着 'a'
由于答案可能会很大，所以请你返回 模 10^9 + 7 之后的结果。
示例 1：
输入：n = 1
输出：5
解释：所有可能的字符串分别是："a", "e", "i" , "o" 和 "u"。
示例 2：
输入：n = 2
输出：10
解释：所有可能的字符串分别是："ae", "ea", "ei", "ia", "ie", "io", "iu", "oi", "ou" 和 "ua"。
示例 3：
输入：n = 5
输出：68
# 字符串中的每个字符都应当是小写元音字母 （‘a’,‘e’,‘i’,‘o’,‘u’）（\texttt{`a'}, \texttt{`e'}, \texttt{`i'}, \texttt{`o'}, \texttt{`u'}）（‘a’,‘e’,‘i’,‘o’,‘u’）；
# 每个元音 ‘a’\texttt{`a'}‘a’ 后面都只能跟着 ‘e’\texttt{`e'}‘e’；
# 每个元音 ‘e’\texttt{`e'}‘e’ 后面只能跟着 ‘a’\texttt{`a'}‘a’ 或者是 ‘i’\texttt{`i'}‘i’；
# 每个元音 ‘i’\texttt{`i'}‘i’ 后面不能再跟着另一个 ‘i’\texttt{`i'}‘i’；
# 每个元音 ‘o’\texttt{`o'}‘o’ 后面只能跟着 ‘i’\texttt{`i'}‘i’ 或者是 ‘u’\texttt{`u'}‘u’；
# 每个元音 ‘u’\texttt{`u'}‘u’ 后面只能跟着 ‘a’\texttt{`a'}‘a’；
# 以上等价于每个字符的前一个字符的规则如下：
#
# 元音字母 ‘a’\texttt{`a'}‘a’ 前面只能跟着 ‘e’,‘i’,‘u’\texttt{`e'}, \texttt{`i'}, \texttt{`u'}‘e’,‘i’,‘u’；
# 元音字母 ‘e’\texttt{`e'}‘e’ 前面只能跟着 ‘a’,‘i’\texttt{`a'}, \texttt{`i'}‘a’,‘i’；
# 每个元音 ‘i’\texttt{`i'}‘i’ 前面只能跟着 ‘e’,‘o’\texttt{`e'}, \texttt{`o'}‘e’,‘o’；
# 每个元音 ‘o’\texttt{`o'}‘o’ 前面只能跟着 ‘i’\texttt{`i'}‘i’；
# 每个元音 ‘u’\texttt{`u'}‘u’ 后面只能跟着 ‘o’,‘i’\texttt{`o'}, \texttt{`i'}‘o’,‘i’；
# 我们设 dp[i][j]\textit{dp}[i][j]dp[i][j] 代表当前长度为 iii 且以字符 jjj 为结尾的字符串的数目，其中在此 j=0,1,2,3,4j = {0,1,2,3,4}j=0,1,2,3,4 分别代表元音字母 ‘a’,‘e’,‘i’,‘o’,‘u’{\texttt{`a'}, \texttt{`e'}, \texttt{`i'}, \texttt{`o'}, \texttt{`u'}}‘a’,‘e’,‘i’,‘o’,‘u’，通过以上的字符规则，我们可以得到动态规划递推公式如下：
class Solution:
    def countVowelPermutation(self, n: int) -> int:##方法一：动态规划##===================================
        dp = (1, 1, 1, 1, 1)
        for _ in range(n - 1):
            dp = ((dp[1] + dp[2] + dp[4]) % 1000000007,
                  (dp[0] + dp[2]) % 1000000007,
                  (dp[1] + dp[3]) % 1000000007,
                  dp[2],
                  (dp[2] + dp[3]) % 1000000007)
        return sum(dp) % 1000000007



# 97. 交错字符串
# 给定三个字符串 s1、s2、s3，请你帮忙验证 s3 是否是由 s1 和 s2 交错 组成的。
# 两个字符串s和t交错的定义与过程如下，其中每个字符串都会被分割成若干 非空子字符串：
# 输入：s1 = "aabcc", s2 = "dbbca", s3 = "aadbbcbcac"输出：true
class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        len1=len(s1)
        len2=len(s2)
        len3=len(s3)
        if(len1+len2!=len3):
            return False
        dp=[[False]*(len2+1) for i in range(len1+1)]
        dp[0][0]=True
        for i in range(1,len1+1):
            dp[i][0]=(dp[i-1][0] and s1[i-1]==s3[i-1])
        for i in range(1,len2+1):
            dp[0][i]=(dp[0][i-1] and s2[i-1]==s3[i-1])
        for i in range(1,len1+1):
            for j in range(1,len2+1):
                dp[i][j]=(dp[i][j-1] and s2[j-1]==s3[i+j-1]) or (dp[i-1][j] and s1[i-1]==s3[i+j-1])
        return dp[-1][-1]


# 221. 最大正方形----dp
# 在一个由 '0' 和 '1' 组成的二维矩阵内，找到只包含 '1' 的最大正方形，并返回其面积。
class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
         nrow = len(matrix)
         ncol = len(matrix[0])
         allmax = 0
         dp = [[0] * ncol for _ in range(nrow)]
         for c in range(ncol):
             dp[0][c] = int(matrix[0][c])
             allmax = max(allmax,dp[0][c])
         for r in range(nrow):
             dp[r][0] = int(matrix[r][0])
             allmax = max(allmax,dp[r][0])
         for r in range(1,nrow):
             for c in range(1,ncol):
                 if matrix[r][c] == '0':
                     dp[r][c] = 0
                 else:
                     dp[r][c] = 1 + min(dp[r-1][c-1], dp[r][c-1], dp[r-1][c])
                     allmax = max(allmax,dp[r][c])
         return allmax**2
# 10. 正则表达式匹配----dp
#给你字符串s和规律p，请实现支持'.'和'*'的正则表达式匹配。
# '.' 匹配任意单个字符
# '*' 匹配零个或多个前面的那一个元素
# 所谓匹配，是要涵盖整个字符串 s的，而不是部分字符串。
# 输入：s = "aa", p = "a"输出：false"a" 无法匹配"aa"
# 输入：s = "aa", p = "a*" 输出：true
# 输入：s = "ab", p = ".*"输出：true
# 解释：".*" 表示可匹配零个或多个（'*'）任意字符（'.'）。
class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m, n = len(s), len(p)
        def matches(i: int, j: int) -> bool:
            if i == 0:
                return False
            if p[j - 1] == '.':
                return True
            return s[i - 1] == p[j - 1]
        #
        f = [[False] * (n + 1) for _ in range(m + 1)]
        f[0][0] = True
        for i in range(m + 1):
            for j in range(1, n + 1):
                if p[j - 1] == '*':
                    f[i][j] |= f[i][j - 2]
                    if matches(i, j - 1):
                        f[i][j] |= f[i - 1][j]
                else:
                    if matches(i, j):
                        f[i][j] |= f[i - 1][j - 1]
        return f[m][n]
#44. 通配符匹配
# 给定一个字符串(s) 和一个字符模式(p)，支持'?'和'*'的通配符匹配。
# '?' 可以匹配任何单个字符。
# '*' 可以匹配任意字符串（包括空字符串）。
# 两个字符串完全匹配才算匹配成功
# 输入:s = "aa"  p = "a"输出: false
# 解释: "a" 无法匹配 "aa" 整个字符串。
# 输入:s = "aa"  p = "*"输出: true
class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m, n = len(s), len(p)
        dp = [[False] * (n + 1) for _ in range(m + 1)]
        dp[0][0] = True
        for i in range(1, n + 1):
            if p[i - 1] == '*':
                dp[0][i] = True
            else:
                break
        #
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if p[j - 1] == '*':
                    dp[i][j] = dp[i][j - 1] | dp[i - 1][j]
                elif p[j - 1] == '?' or s[i - 1] == p[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]
        return dp[-1][-1]#dp[m][n]



# 312. 戳气球----困难
# 有n个气球，编号为0到n-1，每个气球上都标有一个数字，这些数字存在数组nums中。
# 现在要求你戳破所有的气球。戳破第i个气球，你可以获得nums[i-1]*nums[i]*nums[i+1] 枚硬币。 
# 这里的i-1和i+1代表和 i 相邻的两个气球的序号。
# 如果i-1或i+1 超出了数组的边界，那么就当它是一个数字为 1 的气球。
# 求所能获得硬币的最大数量。
# 输入：nums = [3,1,5,8]输出：167
# nums = [3,1,5,8] --> [3,5,8] --> [3,8] --> [8] --> []
# coins =  3*1*5    +   3*5*8   +  1*3*8  + 1*8*1 = 167
# 输入：nums = [1,5]输出：10
# dp[i][j]代表i和j之间的球能获得最大硬币数，k代表最后一个戳破的气球
# 则有dp[i][k] + nums[i]*nums[k]*nums[j] + dp[k][j]。
# 那么dp[i][j]就等于遍历i和j之间的k，找到最大的那个。
# 遍历时，根据i和j之间的区间长度遍历，因为更长的区间来自更短的区间。
# 这样通过动态规划可以得到所有的区间长度。
class Solution:
    def maxCoins(self, nums: List[int]) -> int:
         nums = [1] + nums + [1]##===================================
         dp = [[0]*len(nums) for _ in nums]
         def get_dp(i,j):#dp[i][j]=i到j之间的最大数量（开区间，不包括i和j）
             maxv = 0
             for k in range(i+1,j):
                 tmpv = dp[i][k] + nums[i]*nums[k]*nums[j] + dp[k][j]
                 if tmpv > maxv:
                     maxv = tmpv
             dp[i][j] = maxv
        #
         for delta in range(2,len(nums)):#区间左右之差
             for start in range(0,len(nums)-delta):#区间起始
                 get_dp(start,start+delta)
         return dp[0][-1]


# 剑指 Offer 46. 把数字翻译成字符串#----类似于爬楼梯dp
# 给定一个数字，我们按照如下规则把它翻译为字符串：0 翻译成 “a” ，
# 1 翻译成 “b”，……，11 翻译成 “l”，……，25 翻译成 “z”。一个数字可能有多个翻译。
# 请编程实现一个函数，用来计算一个数字有多少种不同的翻译方法。
# 输入: 12258输出: 5
# 解释: 12258有5种不同的翻译，分别是"bccfi", "bwfi", "bczi", "mcfi"和"mzi"
class Solution:
    def translateNum(self, num: int) -> int:
        s = str(num)
        a = b = 1
        for i in range(2, len(s)+1):
            tmp = s[i-2:i]
            c = a + b if "10" <= tmp <= "25" else a
            b = a
            a = c
        return a


#剑指 Offer 60. n个骰子的点数
# 把n个骰子扔在地上，所有骰子朝上一面的点数之和为s。输入n，打印出s的所有可能的值出现的概率。
# 你需要用一个浮点数数组返回答案，其中第 i 个元素代表这 n 个骰子所能掷出的点数集合中第 i 小的那个的概率。
# 输入: 1
# 输出: [0.16667,0.16667,0.16667,0.16667,0.16667,0.16667]
# 输入: 2
# 输出: [0.02778,0.05556,0.08333,0.11111,0.13889,0.16667,0.13889,0.11111,0.08333,0.05556,0.02778]
# #方法一：暴力法
# 方法二：2d动态规划https://leetcode.cn/problems/nge-tou-zi-de-dian-shu-lcof/solution/rong-yi-li-jie-de-pythondong-tai-gui-hua-fang-fa-b/
class Solution:
    def twoSum(self, n: int) -> List[float]:

        dp = [ [0 for _ in range(6*n+1)] for _ in range(n+1)]
        for i in range(1,7):
            dp[1][i] = 1

        for i in range(2,n+1):
            for j in range(i,i*6+1):
                for k in range(1,7):
                    if j >= k+1:
                        dp[i][j] +=dp[i-1][j-k]
        res = []
        for i in range(n,n*6+1):
            res.append(dp[n][i]*1.0/6**n)
        return res
# 方法二：1d动态规划https://leetcode.cn/problems/nge-tou-zi-de-dian-shu-lcof/solution/jian-zhi-offer-60-n-ge-tou-zi-de-dian-sh-z36d/
class Solution:
    def dicesProbability(self, n: int) -> List[float]:
        dp = [1 / 6] * 6
        for i in range(2, n + 1):
            tmp = [0] * (5 * i + 1)
            for j in range(len(dp)):
                for k in range(6):
                    tmp[j + k] += dp[j] / 6
            dp = tmp
        return dp












