from typing import List
import collections.deque
import sys






# 860. 柠檬水找零
class Solution:
    def lemonadeChange(self, bills: List[int]) -> bool:
        five, ten, twenty = 0, 0, 0
        for bill in bills:
            if bill == 5:
                five += 1
            elif bill == 10:
                if five < 1:
                    return False
                five -= 1
                ten += 1
            else:
                if ten > 0 and five > 0:##===================================
                    ten -= 1
                    five -= 1
                    twenty += 1
                elif five > 2:
                    five -= 3
                    twenty += 1
                else:
                    return False
        return True
#738. 单调递增的数字
class Solution:
    def monotoneIncreasingDigits(self, n: int) -> int:
        a = list(str(n))#10变为1-0
        for i in range(len(a)-1,0,-1):
            if int(a[i]) < int(a[i-1]):
                a[i-1] = str(int(a[i-1]) - 1)
                a[i:] = '9' * (len(a)-i)  #python不需要设置flag值，直接按长度给9就好了
        return int("".join(a))
#
#
#
#
# 1005.K次取反后最大化的数组和
class Solution:
    def largestSumAfterKNegations(self, nums: List[int], K: int) -> int:
        nums = sorted(nums, key=abs, reverse=True)#将nums按绝对值从大到小排列##===================================
        for i in range(len(nums)):
            if K > 0 and nums[i] < 0:
                nums[i] *= -1
                K -= 1
        if K > 0:
            nums[-1] *= (-1)**K #取nums最后一个数只需要写-1
        return sum(nums)
# 134. 加油站
class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        start = 0
        curSum = 0
        totalSum = 0
        for i in range(len(gas)):
            curSum += gas[i] - cost[i]
            if curSum < 0:
                curSum = 0##===================================
                start = i + 1##===================================
            #
            totalSum += gas[i] - cost[i]
        if totalSum < 0:
            return -1
        return start


# 455. 分发饼干
class Solution:
    # 思路2：优先考虑胃口孩子##===================================
    def findContentChildren(self, g: List[int], s: List[int]) -> int:
        g.sort()#孩子
        s.sort()#饼干
        start, count = len(s)-1, 0#饼干
        for index in range(len(g) - 1, -1, -1):#孩子--先喂饱大胃口
            if start >= 0 and g[index] <= s[start]:
                start -= 1
                count += 1
        return count
# 376. 摆动序列----贪心算法
class Solution:
    def wiggleMaxLength(self, nums: List[int]) -> int:
        preC,curC = 0,0
        res = 1#题目里nums长度大于等于1，当长度为1时，其实到不了for循环里去，所以不用考虑nums长度
        for i in range(len(nums) - 1):
            curC = nums[i + 1] - nums[i]
            if  preC*curC <= 0 and curC !=0:#差值为0时，不算摆动##===================================
                res += 1
                preC = curC#如果当前差值和上一个差值为一正一负时，才需要用当前差值替代上一个差值
        return res
# 324. 摆动排序 II
# https://leetcode.cn/problems/wiggle-sort-ii/solution/bai-dong-pai-xu-ii-by-leetcode-solution-no0s/
#nums，将它重新排列成nums[0] < nums[1] > nums[2] < nums[3]的顺序。
# 你可以假设所有输入数组都可以得到满足题目要求的结果。
# 输入：nums = [1,5,1,1,6,4]输出：[1,6,1,5,1,4]
# 解释：[1,4,1,5,1,6] 同样是符合题目要求的结果，可以被判题程序接受。
# 输入：nums = [1,3,2,2,3,1]输出：[2,3,1,3,1,2]
# 方法一：排序----时间复杂度：O(nlogn)，空间复杂度：O(n)
class Solution:
    def wiggleSort(self, nums: List[int]) -> None:
        n = len(nums)
        arr = sorted(nums)
        x = (n + 1) // 2
        j, k = x - 1, n - 1
        for i in range(0, n, 2):
            nums[i] = arr[j]
            if i + 1 < n:
                nums[i + 1] = arr[k]
            j -= 1
            k -= 1

####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
def 困难__两个方向xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
# 135. 分发糖果#--------困难-两个方向
class Solution:
    def candy(self, ratings: List[int]) -> int:
        candyVec = [1] * len(ratings)
        for i in range(1, len(ratings)):
            if ratings[i] > ratings[i - 1]:
                candyVec[i] = candyVec[i - 1] + 1
        #
        for j in range(len(ratings)-2, -1, -1):
            if ratings[j] > ratings[j + 1]:
                candyVec[j] = max(candyVec[j], candyVec[j+1] + 1)
        return sum(candyVec)
# 406. 根据身高重建队列
class Solution:#--------困难-两个方向
    def reconstructQueue(self, people: List[List[int]]) -> List[List[int]]:
        people.sort(key=lambda x: (-x[0], x[1]))
        que = []
        for p in people:
            que.insert(p[1], p)
        return que
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
#
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
def 区间__xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
# 435. 无重叠区间========妈的，求的是相减个数，，，，
        # class Solution:
        #     def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        #         if len(intervals) == 0:
        #             return 0
        #         intervals.sort(key=lambda x: x[1])##===================================##===================================
        #         count = 1 # 记录非交叉区间的个数
        #         end = intervals[0][1] # 记录区间分割点
        #         for i in range(1, len(intervals)):##===================================##===================================
        #             if end <= intervals[i][0]:
        #                 count += 1
        #                 end = intervals[i][1]
        #         return len(intervals) - count
# 435. 无重叠区间========妈的，求的是相减个数，，，，
class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        if not intervals:
            return 0
        intervals.sort(key=lambda x: x[0])  # 按照左边界升序排序
        result = 1  # 不重叠区间数量，初始化为1，因为至少有一个不重叠的区间
        for i in range(1, len(intervals)):
            if  intervals[i - 1][1] <= intervals[i][0]:  # 没有重叠
                result += 1
            else:  # 重叠情况
                intervals[i][1] = min(intervals[i - 1][1], intervals[i][1])  # 更新重叠区间的右边界
        return len(intervals) - result
# 452. 用最少数量的箭引爆气球========重叠区间个数
class Solution:
    def findMinArrowShots(self, points: List[List[int]]) -> int:
        if len(points) == 0:
            return 0
        points.sort(key=lambda x: x[0])##===================================##===================================
        result = 1
        for i in range(1, len(points)):##===================================##===================================
            if points[i - 1][1] < points[i][0]:#气球i和气球i-1不挨着，注意这里不是>=
                result += 1
            else:
                points[i][1] = min(points[i - 1][1], points[i][1])#更新重叠气球最小右边界
        return result
# 56. 合并区间
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        if len(intervals) == 0:
            return intervals
        intervals.sort(key=lambda x: x[0])##===================================##===================================
        result = []
        result.append(intervals[0])
        for i in range(1, len(intervals)):##===================================##===================================
            last = result[-1]
            if last[1] < intervals[i][0]:
                result.append(intervals[i])
            else:
                result[-1] = [last[0], max(last[1], intervals[i][1])]
        return result
# 57. 插入区间
#给你一个 无重叠的 ，按照区间起始端点排序的区间列表。
# 插入一个新的区间，确保列表仍然有序且不重叠（如果有必要的话，可以合并区间）。
# 输入：intervals = [[1,3],[6,9]], newInterval = [2,5]输出：[[1,5],[6,9]]
# 输入：intervals = [[1,2],[3,5],[6,7],[8,10],[12,16]], newInterval = [4,8]
# 输出：[[1,2],[3,10],[12,16]]
# 解释：这是因为新的区间 [4,8] 与 [3,5],[6,7],[8,10] 重叠。
class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        intervals.append(newInterval)
        intervals.sort(key=lambda x: x[0])##===================================##===================================
        result = []
        result.append(intervals[0])
        for i in range(1, len(intervals)):##===================================##===================================
            last = result[-1]
            if last[1] < intervals[i][0]:
                result.append(intervals[i])
            else:
                result[-1] = [last[0], max(last[1], intervals[i][1])]
        return result
class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        intervals.append(newInterval)
        intervals.sort(key=lambda x:(x[0], x[1]))
        for i in range(1, len(intervals)):
            if intervals[i][0] <= intervals[i-1][1]:
                #
                if intervals[i][1] < intervals[i-1][1]:
                    intervals[i] = intervals[i-1]
                    intervals[i-1] = []##===================================
                else :
                    intervals[i] = [intervals[i-1][0], intervals[i][1]]
                    intervals[i-1] = []##===================================
        return [x for x in intervals if x != []]
#
#
#
#

    #class Solution:
    # def partitionLabels(self, s: str) -> List[int]:
    #     hash = [0] * 26
    #     for i in range(len(s)):
    #         hash[ord(s[i])-ord('a')] = i#此处已找到##===================================
    #     #
    #     result = []
    #     left = 0
    #     right = 0
    #     for i in range(len(s)):
    #         right = max(right,  hash[ord(s[i])-ord('a')])
    #         if i == right:
    #             result.append(right - left + 1)
    #             left = i + 1
    #     return result
# 763. 划分字母区间----max
# 字符串 S 由小写字母组成。我们要把这个字符串划分为尽可能多的片段，同一字母最多出现在一个片段中。返回一个表示每个字符串片段的长度的列表。
# 示例：输入：S = "ababcbacadefegdehijhklij"
# 输出：[9,7,8] 解释： 划分结果为 "ababcbaca", "defegde", "hijhklij"。
# 每个字母最多出现在一个片段中。 像 "ababcbacadefegde", "hijhklij" 的划分是错误的，因为划分的片段数较少。
class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        last_occurrence = {}  # 存储每个字符最后出现的位置
        for i, ch in enumerate(s):
            last_occurrence[ch] = i

        result = []
        start = 0
        end = 0
        for i, ch in enumerate(s):
            end = max(end, last_occurrence[ch])  # 找到当前字符出现的最远位置
            if i == end:  # 如果当前位置是最远位置，表示可以分割出一个区间
                result.append(end - start + 1)
                start = i + 1
        return result
#
#
# 1221. 分割平衡字符串----max
# 力扣题目链接(opens new window)
# 在一个 平衡字符串 中，'L' 和 'R' 字符的数量是相同的。
# 给你一个平衡字符串 s，请你将它分割成尽可能多的平衡字符串。
# 注意：分割得到的每个字符串都必须是平衡字符串。
# 返回可以通过分割得到的平衡字符串的 最大数量 。
# 示例 1：
# 输入：s = "RLRRLLRLRL"输出：4
# 解释：s 可以分割为 "RL"、"RRLL"、"RL"、"RL" ，每个子字符串中都包含相同数量的 'L' 和 'R' 。
class Solution:
    def balancedStringSplit(self, s: str) -> int:
        diff = 0 #右左差值
        ans = 0
        for c in s:
            if c == "L":
                diff -= 1
            else:
                diff += 1
            if diff == 0:
                ans += 1
        return ans
#
#
#
#
#659. 分割数组为连续子序列
# 给你一个按升序排序的整数数组 num（可能包含重复数字），
# 请分割成一个或多个至少为3的子序列，每个都由连续整数组成。
# 如果可以完成上述分割，则返回 true ；否则，返回 false 。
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
# 方法二：贪心----#时间复杂度：O(n),空间复杂度：O(n)
class Solution:
    def isPossible(self, nums: List[int]) -> bool:
        res = []
        for n in nums:
            for v in res:
                if n == v[-1] + 1:
                    v.append(n)
                    break
            else:
                res.insert(0, [n])
        return all([len(v) >= 3 for v in res])
s = [2,3,4,4,5,5,6]#2， 3， 4， 4， 5， 5， 6
res = Solution().isPossible(s)
print(res)#True
        #
        #方法一：哈希表 + 最小堆
        class Solution:#时间复杂度：O(nlogn),空间复杂度：O(n)
            def isPossible(self, nums: List[int]) -> bool:
                mp = collections.defaultdict(list)
                #defaultdict(<class 'list'>, {1: [1]})# {1: [], 2: [2]})#{1: [], 2: [], 3: [3]}) #{1: [], 2: [], 3: [1, 3]})
                for x in nums:#{1: [], 2: [], 3: [3], 4: [2]}) #{1: [], 2: [], 3: [], 4: [2, 4]}) #{1: [], 2: [], 3: [], 4: [4], 5: [3]})
                    queue = mp.get(x-1)#{1: [], 2: [], 3: [], 4: [], 5: [3, 5]})
                    if queue:
                        prevLength = heapq.heappop(queue)
                        heapq.heappush(mp[x], prevLength + 1)
                    else:
                        heapq.heappush(mp[x], 1)
                return not any(queue and queue[0] < 3 for queue in mp.values())
        s = [1,2,3,3,4,4,5,5]
        res = Solution().isPossible(s)
        print(res)#True
        # 方法二：贪心----#时间复杂度：O(n),空间复杂度：O(n)
        # class Solution:#时间复杂度：O(n),空间复杂度：O(n)
        #     def isPossible(self, nums: List[int]) -> bool:
        #         countMap = collections.Counter(nums)
        #         endMap = collections.Counter()
        #         for x in nums:
        #             if (count := countMap[x]) > 0:
        #                 if (prevEndCount := endMap.get(x - 1, 0)) > 0:
        #                     countMap[x] -= 1
        #                     endMap[x - 1] = prevEndCount - 1
        #                     endMap[x] += 1
        #                 else:
        #                     if (count1 := countMap.get(x + 1, 0)) > 0 and (count2:=
        #                     countMap.get(x + 2, 0)) > 0:
        #                     countMap[x] -= 1
        #                     countMap[x + 1] -= 1
        #                     countMap[x + 2] -= 1
        #                     endMap[x + 2] += 1
        #                 else:
        #                 return False
        # return True


670. 最大交换
给定一个非负整数，你至多可以交换一次数字中的任意两位。返回你能得到的最大值。
输入: 2736
输出: 7236
解释: 交换数字2和数字7。
输入: 9973
输出: 9973
# 解释: 不需要交换。
        # class Solution:##方法一：直接遍历
        #     def maximumSwap(self, num: int) -> int:
        #         ans = num
        #         s = list(str(num))
        #         for i in range(len(s)):
        #             for j in range(i):
        #                 s[i], s[j] = s[j], s[i]
        #                 ans = max(ans, int(''.join(s)))
        #                 s[i], s[j] = s[j], s[i]
        #         return ans
class Solution:##方法二：贪心
    def maximumSwap(self, num: int) -> int:
        s = list(str(num))
        n = len(s)
        maxIdx = n - 1
        idx1 = idx2 = -1
        for i in range(n - 1, -1, -1):
            if s[i] > s[maxIdx]:
                maxIdx = i
            elif s[i] < s[maxIdx]:
                idx1, idx2 = i, maxIdx
        if idx1 < 0:
            return num
        s[idx1], s[idx2] = s[idx2], s[idx1]
        return int(''.join(s))
print(Solution().maximumSwap(7236))






