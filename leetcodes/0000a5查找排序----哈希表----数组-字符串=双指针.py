

from typing import List
def 快排xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
def 快排xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
def 快排xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
def 快排xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass


#剑指 Offer 45. 把数组排成最小的数
# 输入负整数数组，把数组里所有数字拼接起来排成一个数，
# 打印能拼接出的所有数字中最小的一个。
# 输入: [10,2]输出: "102"
# 输入: [3,30,34,5,9]输出: "3033459"
class Solution:#冒泡排序法O(n^2)
    def minNumber(self, nums: List[int]) -> str:
        def order(a,b):
            if a + b > b + a:
                return True
            else:
                return False
        nums = [str(i) for i in nums]
        # 冒泡排序：邻居两两比较 O(n^2)
        for i in range(len(nums)):
            for j in range(0,len(nums)-i-1):
                if order(nums[j], nums[j+1]):
                    nums[j], nums[j+1] = nums[j+1], nums[j]
        return "".join(nums)
#
#
#912. 排序数组
# 给你一个整数数组 nums，请你将该数组升序排列。
# 输入：nums = [5,2,3,1]输出：[1,2,3,5]
# 冒泡排列：
class Solution:
     def sortArray(self, nums: List[int]) -> List[int]:
         if len(nums)<=1:
             return nums
         n = len(nums)
         for i in range(n-1,-1,-1):
             for j in range(i):
                 if nums[j] > nums[j+1]:
                     nums[j], nums[j+1] = nums[j+1], nums[j]
         return nums

# 快速排序：
class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        if len(nums) >= 2:  # 递归入口及出口
            mid = nums[len(nums)//2]  # 选取基准值，也可以选取第一个或最后一个元素
            left, right = [], []  # 定义基准值左右两侧的列表
            nums.remove(mid)  # 从原始数组中移除基准值
            for num in nums:
                if num >= mid:
                    right.append(num)
                else:
                    left.append(num)
            return self.sortArray(left) + [mid] + self.sortArray(right)
        else:
            return nums
# # 示例：
# array = [2,3,5,7,1,4,6,15,5,2,7,9,10,15,9,17,12]
# print(Solution.sortArray(array))
# # 输出为[1, 2, 2, 3, 4, 5, 5, 6, 7, 7, 9, 9, 10, 12, 15, 15, 17]
# class Solution:
#     def sortArray(self, nums: List[int]) -> List[int]:
#          def swap(i,j):
#              nums[i], nums[j] = nums[j], nums[i]
#          def partition(l,r):
#              pivotv = nums[l]
#              smaller = l
#              for i in range(l,r+1):
#                  if nums[i] < pivotv:
#                      smaller += 1
#                      swap(smaller,i)
#              swap(l,smaller)
#              return smaller
#          def quick_sort(l,r):
#              if l<r:
#                  pivot = partition(l,r)
#                  quick_sort(l,pivot)
#                  quick_sort(pivot+1,r)
#          n = len(nums)
#          quick_sort(0,n-1)
#          return nums


#选择排列：
# 最符合直觉：每次选择一个最小的，然后对剩下的重复此过程。
# 时间O(n^2)，空间O(1)，不稳定(原因是前边的元素可能换到后边，导致顺序破坏)。
class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
     def swap(i,j):
         nums[i], nums[j] = nums[j], nums[i]
     n = len(nums)
     for i in range(n - 1):
         min_index = i
         for j in range(i+1, n):
             if nums[j] < nums[min_index]:
                 min_index = j
         swap(min_index,i)
     return nums


# 插入排序：
class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
     for i in range(1, len(nums)):
         for j in range(i, 0,  -1):
             if nums[j] < nums[j-1]:
                 nums[j], nums[j-1] = nums[j-1], nums[j]
             else:
                 break
     return nums


# 堆排列：
class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
     def swap(i,j):
         nums[i], nums[j] = nums[j], nums[i]
     def build_heap(i,end):
         l = 2*i+1
         r = 2*i+2
         largest = i
         if l<=end and nums[i]<nums[l]:
             largest = l
         if r<=end and nums[largest]<nums[r]:
             largest = r
         if largest != i:
             swap(i,largest)
             # 此时largest与i互换了,因此largest变小了,可能无法作为以它为根节点的堆的root,需要往下调整
             build_heap(largest,end)
     n = len(nums)
     # 建立最大堆
     for i in range(n-1,-1,-1):
         build_heap(i,n-1)
     print(nums)
    ​
     for i in range(n-1,0,-1):
         # 把最大的放在最后
         swap(0,i)
         # 对剩下的重新建立最大堆
         build_heap(0,i-1)
     return nums


# 计数排序：
class Solution:
     def sortArray(self, nums: List[int]) -> List[int]:
         maxv = max(nums)
         minv = min(nums)
         l = [0]*((maxv-minv)+1)
         for v in nums:
             l[v-minv] += 1
         index = 0
         for i in range(len(l)):
             cnt = l[i]
             if cnt>0:
                 for j in range(cnt):
                     nums[index] = minv+i
                     index += 1
         return nums


def  归并排序__数组中的逆序对__xxxxxxxxxxxxxxxxxxxxxxxx():
    pass
# 归并排序：
class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
         n = len(nums)
         if n<=1:
             return nums
         mid = (n-1)//2
         left = self.sortArray(nums[:mid+1])
         right = self.sortArray(nums[mid+1:])
         return self.merge2(nums,left,right)
         ####
         def merge2(self,nums,left,right):
             merged = []
             i = j = 0
             while i<len(left) and j<len(right):
                 if left[i]>right[j]:
                     merged.append(right[j])
                     j+=1
                 else:
                     merged.append(left[i])
                     i+=1
             merged.extend(left[i:]+right[j:])
             return merged


#剑指 Offer 51. 数组中的逆序对----困难
# 两个数字，如果前面大于后面，则这两个数字组成一个逆序对。
# 输入一个数组，求出这个数组中的逆序对的总数。
# 输入: [7,5,6,4]输出: 5
# 归并排序https://leetcode.cn/problems/shu-zu-zhong-de-ni-xu-dui-lcof/solution/jian-zhi-offer-51-shu-zu-zhong-de-ni-xu-pvn2h/
class Solution:#归并排序O(NlogN)----O(N)辅助数组tmpt空间
    def reversePairs(self, nums: List[int]) -> int:
        def merge_sort(l, r):
            if l >= r:  # 终止条件
                return 0
            # 递归划分
            m = (l + r) // 2
            res = merge_sort(l, m)   +merge_sort(m+1, r)
            #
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
                    res += m-i+1#统计逆序对##===================================
            return res
        tmp = [0] * len(nums)#len8
        return merge_sort(0, len(nums)-1)
s = [7,3,2,6,0,1,5,4]
res = Solution().reversePairs(s)
print(res)#17






def  二分xxxxxxxxxxxxxxxxxxxxxxxx():
    pass
class Solution:
    pass

# 69. x 的平方根
# 给你一个非负整数x，计算并返回x的算术平方根。
# 由于返回类型是整数，结果只保留整数部分，小数部分被舍去 。
# 注意：不允许内置函数和算符，例pow(x, 0.5) 或者 x ** 0.5 。
# 输入：x = 4输出：2
# 输入：x = 8输出：2解释：8 的算术平方根是 2.82842...
class Solution:#方法一：袖珍计算器算法----O(1)----O(1)
    def mySqrt(self, x: int) -> int:
        if x == 0:
            return 0
        ans = int(math.exp(0.5 * math.log(x)))
        return ans + 1 if (ans + 1) ** 2 <= x else ans
class Solution:#方法二：二分查找----O(logx)----O(1)
    def mySqrt(self, x: int) -> int:
        l, r, ans = 0, x, -1
        while l <= r:
            mid = (l + r) // 2
            if mid * mid <= x:
                ans = mid
                l = mid + 1
            else:
                r = mid - 1
        return ans
#剑指 Offer 16. 数值的整数次方
# 实现pow(x, n)即计算x的n次幂函数。不得使用库函数，同时不需要考虑大数问题。
# 输入：x = 2.00000, n = 10输出：1024.00000
#方法一：快速幂 + 递归
class Solution:#时间复杂度：O(logn)#空间复杂度：O(logn)
    def myPow(self, x: float, n: int) -> float:
        def quickMul(N):
            if N == 0:
                return 1.0
            y = quickMul(N // 2)
            return y * y if N % 2 == 0 else y * y * x
        return quickMul(n) if n >= 0 else 1.0 / quickMul(-n)
# 方法二：快速幂 + 迭代
class Solution:#时间复杂度：O(logn)#空间复杂度：O(1)
    def myPow(self, x: float, n: int) -> float:
        def quickMul(N):
            ans = 1.0
            # 贡献的初始值为 x
            x_contribute = x
            # 在对 N 进行二进制拆分的同时计算答案
            while N > 0:
                if N % 2 == 1:
                    # 如果 N 二进制表示的最低位为 1，那么需要计入贡献
                    ans *= x_contribute
                # 将贡献不断地平方
                x_contribute *= x_contribute
                # 舍弃 N 二进制表示的最低位，这样我们每次只要判断最低位即可
                N //= 2
            return ans
        return quickMul(n) if n >= 0 else 1.0 / quickMul(-n)



# #724. 寻找数组的中心下标
# 给你一个整数数组 nums ，请计算数组的 中心下标 。
# 数组 中心下标 是数组的一个下标，其左侧所有元素相加的和等于右侧所有元素相加的和。
# 如果中心下标位于数组最左端，那么左侧数之和视为 0 ，因为在下标的左侧不存在元素。
class Solution:
    def pivotIndex(self, nums: List[int]) -> int:
        numSum = sum(nums) #数组总和
        leftSum = 0
        for i in range(len(nums)):
            if numSum - leftSum -nums[i] == leftSum: #左右和相等
                return i
            leftSum += nums[i]
        return -1
#704. 二分查找
#给定一个 n 个元素有序的（升序）整型数组 nums 和一个目标值 target  ，写一个函数搜索 nums 中的 target，
# 如果目标值存在返回下标，否则返回 -1。
class Solution:#----左闭右开区间
    def search(self, nums: List[int], target: int) -> int:
        left,right  =0, len(nums)
        while left < right:
            mid = (left + right) // 2
            if nums[mid] < target:
                left = mid+1
            elif nums[mid] > target:
                right = mid
            else:
                return mid
        return -1
class Solution:#----左闭右闭区间
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1##===================================
        while left <= right:##===================================
            middle = (left + right) // 2
            if nums[middle] < target:
                left = middle + 1##===================================
            elif nums[middle] > target:
                right = middle - 1##===================================
            else:
                return middle
        return -1##===================================




# 287. 寻找重复数
# 给定一个包含n+1个整数的数组nums，
# 其数字都在[1,n]范围内（包括1和n）可知至少存在一个重复的整数。
# 假设 nums 只有 一个重复的整数 ，返回 这个重复的数 。
# 你设计的解决方案必须不修改数组nums且只用常量级 O(1)的额外空间。
# 输入：nums = [1,3,4,2,2]输出：2
class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        left = 1
        right = len(nums)
        while left < right:
            mid = left + (right - left) // 2
            # 统计有多少比中间数小
            cnt = 0
            for num in nums:
                if num <= mid:
                    cnt += 1
            if cnt > mid:
                right = mid
            else:
                left = mid + 1
        return left
# 35. 搜索插入位置
# 给定一个排序数组和一个目标值，在数组中找到目标值，并返回其索引。
# 如果目标值不存在于数组中，返回它将会被按顺序插入的位置。
# ========你可以假设数组中无重复元素。
# 请必须使用时间复杂度为 O(log n) 的算法。
# 输入: nums = [1,3,5,6], target = 5输出: 2
# 输入: nums = [1,3,5,6], target = 2输出: 1
class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums)-1##===================================
        while left <= right:##===================================
            middle = (left + right) // 2
            if nums[middle] < target:
                left = middle + 1##===================================
            elif nums[middle] > target:
                right = middle - 1##===================================
            else:
                return middle
        return right + 1##===================================



# 34. 在排序数组中查找元素的第一个和最后一个位置
# #给定一个按照升序排列的整数数组nums和target。找出在数组中的开始和结束位置。
# 如果数组中不存在目标值 target，返回 [-1, -1]。
#====进阶：你可以设计并实现时间复杂度为 O(log n) 的算法解决此问题吗？
# 输入：nums = [5,7,7,8,8,10], target = 8输出：[3,4]
# 输入：nums = [5,7,7,8,8,10], target = 6输出：[-1,-1]
                # class Solution:
                #     def searchRange(self, nums: List[int], target: int) -> List[int]:
                #         def getRightBorder(nums: List[int], target: int) -> int:
                #             left, right = 0, len(nums) - 1
                #             rightBoder = -2  # 记录一下rightBorder没有被赋值的情况
                #             while left <= right:
                #                 middle = left + (right - left) // 2
                #                 if nums[middle] > target:
                #                     right = middle - 1
                #                 else:  # 寻找右边界，nums[middle] == target的时候更新left
                #                     left = middle + 1
                #                     rightBoder = left##===================================
                #             return rightBoder
                #         def getLeftBorder(nums: List[int], target: int) -> int:
                #             left, right = 0, len(nums) - 1
                #             leftBoder = -2  # 记录一下leftBorder没有被赋值的情况
                #             while left <= right:
                #                 middle = left + (right - left) // 2
                #                 if nums[middle] >= target:
                #                     right = middle - 1;
                #                     leftBoder = right;##===================================
                #                 else: #寻找左边界，nums[middle] == target的时候更新right
                #                     left = middle + 1
                #             return leftBoder
                #         leftBoder = getLeftBorder(nums, target)
                #         rightBoder = getRightBorder(nums, target)
                #         # 情况一
                #         if leftBoder == -2 or rightBoder == -2: return [-1, -1]
                #         # 情况三
                #         if rightBoder - leftBoder > 1: return [leftBoder+1,  rightBoder-1]
                #         # 情况二
                #         return [-1, -1]
class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        left = 0
        right = len(nums) - 1
        while left <= right:
            mid = left + (right - left) // 2
            vmid = nums[mid]
            if vmid < target:
                left = mid + 1
            elif vmid > target:
                right = mid - 1
            else:
                a = b = mid
                while a >= 0 and nums[a] == target:
                    a -= 1
                while b < len(nums) and nums[b] == target:
                    b += 1
                return [a + 1, b - 1]
        return [-1, -1]


# 2951. 找出峰值
# 输入：mountain = [1,4,3,8,5]
# 输出：[1,3]
# 下标从0开始的数组mountain。你的任务是找出数组mountain中的所有峰值。
# 以数组形式返回给定数组中峰值的下标，顺序不限 。
class Solution:
    def findPeaks(self, a: List[int]) -> List[int]:
        return [i for i in range(1, len(a) - 1) if a[i - 1] < a[i] > a[i + 1]]
# BM19 寻找峰值
# 如输入[2,4,1,2,7,8,4]时，会形成两个山峰，
# 一个是索引为1，峰值为4的山峰，另一个是索引为5，峰值为8的山峰，
# 给定一个长度为n的数组nums，请你找到峰值并返回其索引。
# 数组可能包含多个峰值，在这种情况下，返回任何一个所在位置即可。
class Solution:
    def findPeakElement(self , nums: List[int]) -> int:
        left = 0
        right = len(nums) - 1
        # 二分法
        while left < right:
            mid = int((left + right) / 2)
            # 右边是往下，不一定有坡峰
            if nums[mid] > nums[mid+1]:
                right = mid
            # 右边是往上，一定能找到波峰
            else:
                left = mid + 1
        # 其中一个波峰
        return right
# 1901. 寻找峰值 II
# 一个 2D 网格中的 峰值 是指那些 严格大于 其相邻格子(上、下、左、右)的元素。
# 给你一个 从 0 开始编号 的 m x n 矩阵 mat ，其中任意两个相邻格子的值都 不相同 。
# 找出 任意一个 峰值 mat[i][j] 并 返回其位置 [i,j] 。
# 写法二：左闭右开区间
class Solution:
    def findPeakGrid(self, mat: List[List[int]]) -> List[int]:
        left, right = 0, len(mat) - 1
        while left < right:
            i = (left + right) // 2
            mx = max(mat[i])
            if mx > mat[i + 1][mat[i].index(mx)]:
                right = i  # 峰顶行号 <= i
            else:
                left = i + 1  # 峰顶行号 > i
        i = left
        return [i, mat[i].index(max(mat[i]))]


154. 寻找旋转排序数组中的最小值 II
数组预先按照升序排列，经由 1 到 n 次 旋转 后，得到输入数组。例如，
原数组 nums = [0,1,4,4,5,6,7] 在变化后可能得到：若旋转 4 次，则可以得到 [4,5,6,7,0,1,4]
注意，数组 [a[0], a[1], a[2], ..., a[n-1]] 旋转一次 的结果为数组 [a[n-1], a[0], a[1], a[2], ..., a[n-2]] 。
存在重复元素值的数组nums，它原来是一个升序排列的数组，并按上述情形进行了多次旋转。请你找出并返回数组中的最小元素。
# 输入：nums = [1,3,5]
# 输出：1
# 输入：nums = [2,2,2,0,1]
# 输出：0
class Solution:
    def findMin(self, nums: List[int]) -> int:
        left, right = 0, len(nums) - 1
        while left < right:
            # mid = left + (right - left) // 2
            mid = (left + right) // 2
            if nums[mid] > nums[right]:
                left = mid + 1
            elif nums[mid] < nums[right]:
                right = mid
            else:
                right -= 1
        return nums[left]


#153. 寻找旋转排序数组中的最小值
# 已知一个长度为 n 的数组，预先按照升序排列，经由 1 到 n 次 旋转 后，得到输入数组。
# 例如，原数组 nums = [0,1,2,4,5,6,7] 在变化后可能得到：
# 若旋转 4 次，则可以得到 [4,5,6,7,0,1,2]
# 若旋转 7 次，则可以得到 [0,1,2,4,5,6,7]
# 注意，数组 [a[0], a[1], a[2], ..., a[n-1]] 旋转一次 的结果为数组 [a[n-1], a[0],
# 给你一个元素值 互不相同 的数组 nums ，它原来是一个升序排列的数组，
# 你必须设计一个时间复杂度为 O(log n) 的算法解决此问题。
class Solution:
    def minNumberInRotateArray(self , nums: List[int]) -> int:
        # write code here
         left, right = 0, len(nums) - 1
         while left < right: #旋转数组的话，不能=，因为可能right=left，无限循环
             mid = (left + right) // 2
             if nums[mid] > nums[right]:##===================================
                 left = mid + 1##===================================
             elif nums[mid] == nums[right]:##===================================
                 right -= 1##===================================
             else:
                 right = mid
         return nums[right]#nums[left]一样，因为最终两者相同。
#33. 搜索旋转排序数组
#例如， [0,1,2,4,5,6,7] 在下标 3 处经旋转后可能变为 [4,5,6,7,0,1,2] 。
# 给你旋转后的数组nums和一个整数target，如果存在target ，则返回下标，否则返回-1
# 你必须设计一个时间复杂度为 O(log n) 的算法解决此问题。
# 输入：nums = [4,5,6,7,0,1,2], target = 0输出：4
class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left = 0
        right = len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] > nums[right]:#左半段有序
                if nums[left] <= target < nums[mid]:
                    right = mid - 1
                else:
                    left = mid + 1
            else:#右半段有序
                if nums[mid] < target <= nums[right]:
                    left = mid + 1
                else:
                    right = mid - 1
        return -1





def 数字数字2d____螺旋矩阵II____():
    pass
# 6. Z 字形变换
# 将一个给定字符串 s 根据给定的行数 numRows ，
# 以从上往下、从左到右进行Z字形排列。
# P   A   H   N
# A P L S I I G
# Y   I   R
# 输入s= PAYPALISHIRING", numRows=3, 输出："PAHNAPLSIIGYIR"
class Solution:#https://leetcode.cn/problems/zigzag-conversion/solution/zzi-xing-bian-huan-by-jyd/
    def convert(self, s: str, numRows: int) -> str:
        if numRows < 2: return s
        res = ["" for _ in range(numRows)]
        i, flag = 0, -1
        for c in s:
            res[i] += c
            if i == 0 or i == numRows-1:
                flag = -flag
            i += flag
        return "".join(res)#O(N)----O(N)
# 73. 矩阵置零--mxn矩阵2d--
#如果一个元素为0，则所在行和列的所有元素都设为0。请使用原地算法。
class Solution:#----O(mn)----O(m+n)
    def setZeroes(self, matrix: List[List[int]]) -> None:
        m, n = len(matrix), len(matrix[0])
        row, col = [False] * m, [False] * n
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == 0:
                    row[i] = col[j] = True
        #
        for i in range(m):
            for j in range(n):
                if row[i] or col[j]:
                    matrix[i][j] = 0
#剑指 Offer 29. 顺时针打印矩阵
# 输入一个矩阵，按照从外向里以顺时针的顺序依次打印出每一个数字。
# 输入：matrix = [[1,2,3],[4,5,6],[7,8,9]]输出：[1,2,3,6,9,8,7,4,5]
#
# 54. 螺旋矩阵--------官方代码
#给你一个 m 行 n 列的矩阵 matrix ，请按照 顺时针螺旋顺序 ，返回矩阵中的所有元素。
# 输入：matrix = [[1,2,3],[4,5,6],[7,8,9]]    输出：[1,2,3,6,9,8,7,4,5]
class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        if not matrix or not matrix[0]:
            return list()
        rows, columns = len(matrix), len(matrix[0])
        order = list()
        left, right, top, bottom = 0,  columns-1,  0,  rows-1
        while left <= right and top <= bottom:
            for column in range(left, right + 1):
                order.append(matrix[top][column])
            for row in range(top + 1, bottom + 1):
                order.append(matrix[row][right])
            #
            if left < right and top < bottom:
                for column in range(right - 1, left, -1):
                    order.append(matrix[bottom][column])
                for row in range(bottom, top, -1):
                    order.append(matrix[row][left])
            left, right, top, bottom = left+1,  right-1,  top+1,   bottom-1
        return order
# 59.螺旋矩阵II
# 给定一个正整数 n，生成一个包含 1 到 n^2 所有元素，且元素按顺时针顺序螺旋排列的正方形矩阵。
class Solution:
    def generateMatrix(self, n: int) -> List[List[int]]:
        # 初始化要填充的正方形
        matrix = [[0] * n for _ in range(n)]
        left, right, up, down = 0, n - 1, 0, n - 1
        number = 1  # 要填充的数字
        while left < right and up < down:
            # 从左到右填充上边
            for x in range(left, right):
                matrix[up][x] = number
                number += 1

            # 从上到下填充右边
            for y in range(up, down):
                matrix[y][right] = number
                number += 1

            # 从右到左填充下边
            for x in range(right, left, -1):
                matrix[down][x] = number
                number += 1

            # 从下到上填充左边
            for y in range(down, up, -1):
                matrix[y][left] = number
                number += 1

            # 缩小要填充的范围
            left += 1
            right -= 1
            up += 1
            down -= 1
        # 如果阶数为奇数，额外填充一次中心
        if n % 2:
            matrix[n // 2][n // 2] = number
        return matrix




# 48. 旋转图像
# 给定一个 n × n 的二维矩阵 matrix 表示一个图像。请你将图像顺时针旋转 90 度。
# 你必须在 原地 旋转图像，这意味着你需要直接修改输入的二维矩阵。请不要 使用另一个矩阵来旋转图像。
# 输入：matrix = [[1,2,3],[4,5,6],[7,8,9]]
# 输出：[[7,4,1],[8,5,2],[9,6,3]]
# 对于矩阵中第 ii 行的第 jj 个元素，在旋转后，它出现在倒数第 ii 列的第 jj 个位置。
# 我们将其翻译成代码。由于矩阵中的行列从 00 开始计数，
# 因此对于矩阵中的元素matrix[row][{col]，在旋转后它的新位置为matrixnew[col][n−row−1]。
class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        # Python 这里不能 matrix_new = matrix 或 matrix_new = matrix[:] 因为是引用拷贝
        matrix_new = [[0] * n for _ in range(n)]
        for i in range(n):
            for j in range(n):
                matrix_new[j][n - i - 1] = matrix[i][j]
        # 不能写成 matrix = matrix_new
        matrix[:] = matrix_new
        # class Solution:
        #     def rotate(self, matrix: List[List[int]]) -> None:
        #         n = len(matrix)
        #         for i in range(n // 2):
        #             for j in range((n + 1) // 2):
        #                 matrix[i][j], \
        #                 matrix[n - j - 1][i], \
        #                 matrix[n - i - 1][n - j - 1], \
        #                 matrix[j][n - i - 1] \
        #                         = matrix[n - j - 1][i], matrix[n-i-1][n-j-1],\
        #                           matrix[j][n - i - 1], matrix[i][j]
         # class Solution:
         #     def rotate(self, matrix: List[List[int]]) -> None:
         #         # 旋转边: 上边，右边，下边，左边==左边，上边，右边，下边
         #         n = len(matrix)
         #         start,end = 0,n-1
         #         while end > start:
         #             for i in range(start,end):
         #                 matrix[start][i],\
         #                 matrix[i][end],\
         #                 matrix[end][end-(i-start)],\
         #                 matrix[end-(i-start)][start] = \
         #                     matrix[end-(i-start)][start], matrix[start][i],\
         #                     matrix[i][end], matrix[end][end-(i-start)]
         #             end-=1
         #             start+=1




# 74. 搜索二维矩阵
# 编写一个高效的算法来判断 m x n 矩阵中，是否存在一个目标值。该矩阵具有如下特性：
# 每行中的整数从左到右按升序排列。每行的第一个整数大于前一行的最后一个整数。
# 输入：matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]], target = 3
# 输出：true
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for row in matrix:
            for element in row:
                if element == target:
                    return True
        return False
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])
        low = 0
        high = m*n - 1
        while (low <= high):
            mid =int((high-low)/2 + low)##===================================
            x = matrix[int(mid/n)][mid%n]##===================================
            ####x = matrix[mid/n)][mid % n]
            if (x < target):
                low = mid + 1
            elif (x > target):
                high = mid - 1
            else:
                return True
        return False
# 240. 搜索二维矩阵II
# 编写一个高效的算法来搜索 m x n 矩阵 matrix 中的一个目标值 target 。该矩阵具有以下特性：
# 每行的元素从左到右升序排列。
# 每列的元素从上到下升序排列。
# 输入：matrix = [[1,4,7,11,15],[2,5,8,12,19],[3,6,9,16,22],[10,13,14,17,24]], target = 5
# 输出：true
# 方法一：直接查找
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for row in matrix:
            for element in row:
                if element == target:
                    return True
        return False#时间复杂度：O(mn)----空间复杂度：O(1)
# # 方法二：二分查找
# class Solution:
#     def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
#         for row in matrix:
#             idx = bisect.bisect_left(row, target)
#             if idx < len(row) and row[idx] == target:
#                 return True
#         return False
# 方法二：二分查找
class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        nr = len(matrix)
        nc = len(matrix[0])
        m = 0
        n = nc - 1
        while m < nr and n >= 0:
            if matrix[m][n] == target:
                return True
            elif matrix[m][n] < target:
                m += 1
            else:
                n -= 1
        return False
##===================================
##===================================
##===================================
##===================================
# 378. 有序矩阵中第 K 小的元素
#给你一个 n x n 矩阵 matrix ，其中每行和每列元素均按升序排序，找到矩阵中第 k 小的元素。
# 请注意，它是 排序后 的第 k 小元素，而不是第 k 个 不同 的元素。
# 你必须找到一个内存复杂度优于 O(n2) 的解决方案。
# 输入：matrix = [[1,5,9],[10,11,13],[12,13,15]], k = 8输出：13
# 解释：矩阵中的元素为 [1,5,9,10,11,12,13,13,15]，第 8 小元素是 13
# 输入：matrix = [[-5]], k = 1输出：-5
class Solution:#方法一：直接排序O(n2logn)----O(n 2)
    def kthSmallest(self, matrix: List[List[int]], k: int) -> int:
        rec = sorted(sum(matrix, []))
        return rec[k - 1]
class Solution:#方法二：二分查找----O(nlog(r−l))----o(1)
    def kthSmallest(self, matrix: List[List[int]], k: int) -> int:
        n = len(matrix)
        def check(mid):
            i, j = n - 1, 0
            num = 0
            while i >= 0 and j < n:
                if matrix[i][j] <= mid:
                    num += i + 1
                    j += 1
                else:
                    i -= 1
            return num >= k
        left, right = matrix[0][0], matrix[-1][-1]
        while left < right:
            mid = (left + right) // 2
            if check(mid):
                right = mid
            else:
                left = mid + 1
        return left
class Solution:#方法三：归并排序----O(klogn)----O(n)
    def kthSmallest(self, matrix: List[List[int]], k: int) -> int:
        n = len(matrix)
        pq = [(matrix[i][0], i, 0) for i in range(n)]
        heapq.heapify(pq)##===================================
        ret = 0
        for i in range(k-1):
            num, x, y = heapq.heappop(pq)
            if y != n - 1:
                heapq.heappush(pq, (matrix[x][y + 1], x, y + 1))
        return heapq.heappop(pq)[0]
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
def 哈希xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
def 哈希xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
def 哈希xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
def 哈希xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
## BM51 数组中出现次数超过一半的数字
class Solution:
    def MoreThanHalfNum_Solution(self , numbers: List[int]) -> int:
        #无序哈希表统计每个数字出现的次数
        mp = dict()
        #遍历数组
        for i in range(len(numbers)):
            if numbers[i] in mp:
                #哈希表中相应数字个数加1
                mp[numbers[i]] += 1
            else:
                mp[numbers[i]] = 1
            #一旦有个数大于长度一半的情况即可返回
            if mp[numbers[i]] > (int)(len(numbers) / 2):
                return numbers[i]
        return 0
## BM52 数组中只出现一次的两个数字
class Solution:
    def FindNumsAppearOnce(self , array: List[int]) -> List[int]:
        mp = dict()
        res = list()
        #遍历数组
        for i in range(len(array)):
            #统计每个数出现的频率
            if array[i] in mp:
                mp[array[i]] += 1
            else:
                mp[array[i]] = 1
        #再次遍历数组
        for i in range(len(array)):
            #找到频率为1的两个数
            if mp[array[i]] == 1:
                res.append(array[i])
        #整理次序
        res.sort(reverse=False)
        return res
#41. 缺失的第一个正数----困难
# 给你一个未排序的整数数组nums ，请你找出其中没有出现的最小的正整数。
# 请你实现时间复杂度为 O(n) 并且只使用常数级别额外空间的解决方案。
# 输入：nums = [1,2,0]输出：3
# 输入：nums = [3,4,-1,1]输出：2
# 输入：nums = [7,8,9,11,12]输出：1
class Solution:
    def minNumberDisappeared(self , nums: List[int]) -> int:
        n = len(nums)
        mp = dict()
        #哈希表记录数组中出现的每个数字
        for i in range(n):
            if nums[i] in mp:
                mp[nums[i]] += 1
            else:
                mp[nums[i]] = 1
        res = 1
        #从1开始找到哈希表中第一个没有出现的正整数
        while res in mp:
            res += 1
        return res
        # class Solution:
        #     def firstMissingPositive(self, nums: List[int]) -> int:
        #         n = len(nums)
        #         for i in range(n):
        #             while 1 <= nums[i] <= n and nums[nums[i] - 1] != nums[i]:
        #                 nums[nums[i]-1], nums[i]    =nums[i], nums[nums[i]-1]
        #         for i in range(n):
        #             if nums[i] != i + 1:
        #                 return i + 1
        #         return n + 1
#

                                                            # 217. 存在重复元素
                                                            # 给你一个整数数组nums。如果任一值在数组中出现至少两次 ，返回true ；如果数组中每个元素互不相同，返回 false 。
                                                            # 输入：nums = [1,2,3,1]
                                                            # 输出：true
                                                            # class Solution:
                                                            #     def containsDuplicate(self, nums: List[int]) -> bool:
                                                            #         nums.sort()
                                                            #         for i in range(len(nums) - 1):
                                                            #             if nums[i] == nums[i + 1]:
                                                            #                 return True
                                                            #         return False

                                                            # 169. 多数元素
                                                            # nums，返回其中的多数元素--指在数组中出现次数大于的元素。
                                                            # 你可以假设数组是非空的，并且给定的数组总是存在多数元素。
                                                            # 输入：nums = [3,2,3]输出：3
                                                            # 方法一：哈希表
                                                            class Solution:
                                                                def majorityElement(self, nums: List[int]) -> int:
                                                                    counts = collections.Counter(nums)
                                                                    # return max(counts.keys(), key=counts.get)
                                                                    #
                                                                    k = -1
                                                                    maxcount = max(counts.values())
                                                                    # for key in counts.keys():
                                                                    #     if counts[key] == maxcount:
                                                                    #         k = key
                                                                    # return k
                                                                    #
                                                                    for i in nums:
                                                                        if counts[i] == maxcount:
                                                                            return i
                                                                    return k


                                                            # 方法二：排序
                                                            class Solution:
                                                                def majorityElement(self, nums: List[int]) -> int:
                                                                    nums.sort()
                                                                    return nums[len(nums) // 2]


                                                            # 方法三：随机化
                                                            import random


                                                            class Solution:
                                                                def majorityElement(self, nums: List[int]) -> int:
                                                                    majority_count = len(nums) // 2
                                                                    while True:
                                                                        candidate = random.choice(nums)
                                                                        if sum(1 for elem in nums if elem == candidate) > majority_count:
                                                                            return candidate

                                                                # 方法四：分治
                                                                class Solution:
                                                                    def majorityElement(self, nums: List[int]) -> int:
                                                                        def majority_element_rec(lo, hi) -> int:
                                                                            # base case; the only element in an array of size 1 is the majority
                                                                            # element.
                                                                            if lo == hi:
                                                                                return nums[lo]

                                                                            # recurse on left and right halves of this slice.
                                                                            mid = (hi - lo) // 2 + lo
                                                                            left = majority_element_rec(lo, mid)
                                                                            right = majority_element_rec(mid + 1, hi)

                                                                            # if the two halves agree on the majority element, return it.
                                                                            if left == right:
                                                                                return left

                                                                            # otherwise, count each element and return the "winner".
                                                                            left_count = sum(1 for i in range(lo, hi + 1) if nums[i] == left)
                                                                            right_count = sum(1 for i in range(lo, hi + 1) if nums[i] == right)
                                                                            return left if left_count > right_count else right

                                                                        return majority_element_rec(0, len(nums) - 1)


                                                            # 136. 只出现一次的数字
                                                            # 除了某个元素只出现一次以外，其余每个元素均出现两次。找出那个只出现了一次的元素。
                                                            # 你的算法应该具有线性时间复杂度。 你可以不使用额外空间来实现吗？
                                                            # 输入: [2,2,1]输出: 1
                                                            # 思路1：转为set去重，则 sum(set) * 2 = sum(原始数据) + 出现一次的元素
                                                            class Solution:
                                                                def singleNumber(self, nums: List[int]) -> int:
                                                                    print(sum(set(nums)) * 2)
                                                                    return sum(set(nums)) * 2 - sum(nums)

                                                                # 思路2：以^代表二进制下的异或，则有a^a=0，0^a=a。
                                                                # 并且异或是满足交换律的，因此 a^b^a=a^a^b=0^b=b。
                                                                # 因此对所有元素异或，出现偶数次的元素变为0，最后结果就是只出现一次的值。
                                                                class Solution:
                                                                    def singleNumber(self, nums: List[int]) -> int:
                                                                        # tmp = 0
                                                                        # for i in nums:
                                                                        #     tmp = tmp ^ i
                                                                        # return tmp
                                                                        #
                                                                        counts = collections.Counter(nums)
                                                                        #
                                                                        k = -1
                                                                        for i in nums:
                                                                            if counts[i] == 1:
                                                                                return i
                                                                        return k
                                                                # 448. 找到所有数组中消失的数字
                                                                # 给你一个含 n 个整数的数组 nums ，其中 nums[i] 在区间 [1, n] 内。
                                                                # 请你找出所有在 [1, n] 范围内但没有出现在 nums 中的数字，并以数组的形式返回结果。
                                                                # 输入：nums = [4,3,2,7,8,2,3,1]输出：[5,6]
                                                                # 输入：nums = [1,1]输出：[2]


                                                            class Solution:
                                                                def findDisappearedNumbers(self, nums: List[int]) -> List[int]:
                                                                    n = len(nums)
                                                                    for i in range(n):
                                                                        v = abs(nums[i])
                                                                        nums[v - 1] = - abs(nums[v - 1])  # v对应的索引为v-1，将其变为负数
                                                                    return [i + 1 for i in range(n) if nums[i] > 0]


                                                            # #剑指 Offer 56 - I. 数组中数字出现的次数----1次
                                                            # # 要求时间复杂度是O(n)，空间复杂度是O(1)。
                                                            # # 输入：nums = [4,1,4,6]输出：[1,6] 或 [6,1]
                                                            # class Solution:
                                                            #     def singleNumbers(self, nums: List[int]) -> List[int]:
                                                            #         counts = collections.Counter(nums)
                                                            #         #
                                                            #         res = []
                                                            #         for i in nums:
                                                            #             if counts[i] == 1:
                                                            #                 res.append(i)
                                                            #         return res
                                                            # 剑指 Offer 50. 第一个只出现一次的字符
                                                            # s中找出第一个只出现一次的字符。如果没有，空
                                                            # 输入：s = "abaccdeff"输出：'b'
                                                            # 输入：s = "" 输出：' '
                                                            class Solution:  # 方法一：哈希表
                                                                def firstUniqChar(self, nums: str) -> str:
                                                                    # counts = {}
                                                                    # for c in nums:
                                                                    #     counts[c] = counts.get(c, 0) + 1
                                                                    counts = collections.Counter(list(nums))
                                                                    counts = collections.Counter(nums)
                                                                    #
                                                                    k = " "
                                                                    for i in nums:
                                                                        if counts[i] == 1:
                                                                            return i
                                                                    return k


                                                            # 剑指 Offer 53 - I. 在排序数组中查找数字 I
                                                            # 统计一个数字在排序数组中出现的次数。
                                                            # 输入nums = [5,7,7,8,8,10], target=8 输出: 2
                                                            class Solution:
                                                                def search(self, nums: List[int], target: int) -> int:
                                                                    counts = collections.Counter(nums)
                                                                    #
                                                                    k = 0
                                                                    for i in nums:
                                                                        if i == target:
                                                                            return counts[i]
                                                                    return k


                                                            #
                                                            #
                                                            #
                                                            #
                                                            # 剑指 Offer 53 - II. 0～n-1中缺失的数字
                                                            # 长度为n-1的递增排序数组中的所有数字都是唯一的，
                                                            # 并且每个数字都在范围0～n-1之内。
                                                            # 0～n-1的n个数中只一个数字不在数组中，找出
                                                            # 输入: [0,1,3]输出: 2
                                                            class Solution:
                                                                def missingNumber(self, nums: List[int]) -> int:
                                                                    n = len(nums)
                                                                    for i in range(n):
                                                                        if i not in nums:
                                                                            return i
                                                                    return n
                                        2529. 正整数和负整数的最大计数
                                        给你一个按 非递减顺序 排列的数组 nums ，返回正整数数目和负整数数目中的最大值。
                                        如果 nums 中正整数的数目是 pos ，而负整数的数目是 neg ，返回 pos 和 neg二者中的最大值。
                                        注意：0 既不是正整数也不是负整数。
                                        输入：nums = [-2,-1,-1,1,2,3]
                                        输出：3
                                        解释：共有 3 个正整数和 3 个负整数。计数得到的最大值是 3 。
                                        class Solution {##方法一：遍历##===================================
                                        public:
                                            int maximumCount(vector<int>& nums) {
                                                int pos = 0, neg = 0;
                                                for (int num : nums) {
                                                    if (num > 0) {
                                                        pos++;
                                                    } else if (num < 0) {
                                                        neg++;
                                                    }
                                                }
                                                return max(pos, neg);
                                            }
                                        };
                                        class Solution {##方法二：二分查找##===================================
                                        public:
                                            int lowerBound(vector<int>& nums, int val) {
                                                int l = 0, r = nums.size();
                                                while (l < r) {
                                                    int m = (l + r) / 2;
                                                    if (nums[m] >= val) {
                                                        r = m;
                                                    } else {
                                                        l = m + 1;
                                                    }
                                                }
                                                return l;
                                            }

                                            int maximumCount(vector<int>& nums) {
                                                int pos1 = lowerBound(nums, 0);
                                                int pos2 = lowerBound(nums, 1);
                                                return max(pos1, (int) nums.size() - pos2);
                                            }
                                        };
##===================================##===================================##===================================##===================================
def 哈希1():
    pass
#1207. 独一无二的出现次数========[]
# 给你一个整数数组 arr，请你帮忙统计数组中每个数的出现次数。
# 如果每个数的出现次数都是独一无二的，就返回 true；否则返回 false。
# 输入：arr = [1,2,2,1,1,3]输出：true
# 解释：在该数组中，1出现了3次，2出现了2次，3只出现了1次。没有两个数的出现次数相同。
                # ####1 <= arr.length <= 1000
                # ####-1000 <= arr[i] <= 1000
                # class Solution:
                #     def uniqueOccurrences(self, arr: List[int]) -> bool:
                #         count = [0] * 2002
                #         for i in range(len(arr)):
                #             count[arr[i] + 1000] += 1 # 防止负数作为下标
                #         #
                #         freq = [False] * 1002 # 标记相同频率是否重复出现
                #         for i in range(2001):
                #             if count[i] > 0:
                #                 if freq[count[i]] == False:
                #                     freq[count[i]] = True
                #                 else:
                #                     return False
                #         return True
# 方法 2： map 在哈西法的应用
class Solution:
    def uniqueOccurrences(self, arr: List[int]) -> bool:
        ref = dict()
        for i in range(len(arr)):
            ref[arr[i]] = ref.get(arr[i], 0) + 1
        value_list = sorted(ref.values())
        for i in range(len(value_list) - 1):
            if value_list[i + 1] == value_list[i]:
                return False
        return True


# 1365. 有多少小于当前数字的数字========dict
#给你一个数组nums，对于其中每个元素nums[i]，请你统计数组中比它小的所有数字的数目。
class Solution:
    def smallerNumbersThanCurrent(self, nums: List[int]) -> List[int]:
        res = nums[:]
        res.sort()#从小到大排序之后，元素下标就是小于当前数字的数字
        hash = dict()####字典--哈希##===================================
        for i, num in enumerate(res):
            if num  not in hash.keys():#遇到了相同的数字，那么不需要更新该 number 的情况
                hash[num] = i
        #
        for i, num in enumerate(nums):
            res[i] = hash[num]
        return res






##===================================##===================================##===================================##===================================
def 哈希2():
    pass
# 242. 有效的字母异位词
# 给定两个字符串 s 和 t ，编写一个函数来判断 t 是否是 s 的字母异位词。
# 注意：若 s 和 t 中每个字符出现的次数都相同，则称 s 和 t 互为字母异位词。
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        from collections import defaultdict##===================================
        s_dict = defaultdict(int)##===================================
        t_dict = defaultdict(int)##===================================
        for x in s:
            s_dict[x] += 1
        for x in t:
            t_dict[x] += 1
        return s_dict == t_dict
#49. 字母异位词分组
# 给你一个字符串数组，请你将字母异位词组合在一起。
# 字母异位词是由重新排列源单词的字母得到的一个新单词
class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
         d = {}
         for s in strs:
             sort_s = ''.join(sorted(s))
             d[sort_s] = d.get(sort_s,[])+[s]
         return list(d.values())
#383. 赎金信
# 为了不在赎金信中暴露字迹，从杂志上搜索各个需要的字母，组成单词来表达意思。
# 给你一个赎金信 (ransomNote) 字符串和一个杂志(magazine)字符串，判断 ransomNote 能不能由 magazines 里面的字符构成。
# 如果可以构成，返回 true ；否则返回 false 。
class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:
        from collections import defaultdict
        hashmap = defaultdict(int)
        for x in magazine:
            hashmap[x] += 1
        for x in ransomNote:
            value = hashmap.get(x)
            if value is None or value == 0:
                return False
            else:
                hashmap[x] -= 1##===================================
        return True
##===================================
##===================================
##===================================
##===================================
#
#
# 349. 两个数组的交集====与上题意思相通的====
# 给定两个数组，编写一个函数来计算它们的交集。
class Solution:
    def intersection(self, nums1: List[int], nums2: List[int]) -> List[int]:
        return list(set(nums1) & set(nums2))    # 两个数组先变成集合，求交集后还原为数组




# 454. 四数相加 II
# 给你四个整数数组 nums1、nums2、nums3 和 nums4 ，数组长度都是 n ，请你计算有多少个元组 (i, j, k, l) 能满足：
# 0 <= i, j, k, l < n nums1[i] + nums2[j] + nums3[k] + nums4[l] == 0
# 下面这个写法更为简洁，但是表达的是同样的算法
class Solution:
    def fourSumCount(self, nums1: List[int], nums2: List[int], nums3: List[int], nums4: List[int]) -> int:
        from collections import defaultdict  ##===================================
        hashmap = defaultdict(int)  ##===================================
        for x1 in nums1:
            for x2 in nums2:
                hashmap[x1 + x2] += 1
        #
        count = 0
        for x3 in nums3:
            for x4 in nums4:
                key = 0 - x3 - x4
                value = hashmap[key]  # 若差值(key)不存在，则value被赋值0
                count += value
        return count


# 202. 快乐数
# 编写一个算法来判断一个数 n 是不是快乐数。
# 「快乐数」定义为：
# 对于一个正整数，每一次将该数替换为它每个位置上的数字的平方和。
# 然后重复这个过程直到这个数变为 1，也可能是 无限循环 但始终变不到 1。
# 如果 可以变为  1，那么这个数就是快乐数。
class Solution:
    def isHappy(self, n: int) -> bool:
        def calculate_happy(num):
            sum_ = 0
            # 从个位开始依次取，平方求和
            while num:
                sum_ += (num % 10) ** 2
                num = num // 10
            return sum_
        # 记录中间结果
        record = set()
        while True:
            n = calculate_happy(n)
            if n == 1:
                return True
            #
            #
            # 如果中间结果重复出现，说明陷入死循环了，该数不是快乐数
            if n in record:##===================================
                return False
            else:
                record.add(n)
def 数字双指针xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
def 数字双指针xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
def 数字双指针xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
def 数字双指针xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
#26. 删除有序数组中的重复项
# 输入：nums = [1,1,2]
# 输出：2, nums = [1,2,_]
class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        # if not nums:
        #     return 0
        fast = slow = 1##===================================
        while fast < len(nums):
            if nums[fast] != nums[fast-1]:
                nums[slow] = nums[fast]
                slow += 1
            fast += 1
        return slow
    #  res= []
    #  for i in nums:
    #      if i not in res:
    #          res.append(i)
    #  return len(res)
#80. 删除有序数组中的重复项 II
#给你一个有序数组nums，请你原地删除重复出现的元素，
# 使得出现次数超过两次的元素只出现两次，返回删除后数组的新长度
#输入：nums = [1,1,1,2,2,3]输出：5, nums = [1,1,2,2,3]
# 输入：nums = [0,0,1,1,1,1,2,3,3]输出：7, nums = [0,0,1,1,2,3,3]
class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        numsSize = len(nums)
        slow = 2
        fast = 2
        while (fast < numsSize):
            if (nums[slow-2] != nums[fast]):
                nums[slow] = nums[fast]
                slow += 1
            fast += 1
        return slow
# 27. 移除元素
# 给你一个数组 nums 和一个值 val，你需要 原地 移除所有数值等于 val 的元素，
# 并返回移除后数组的新长度。
class Solution:
    """双指针法
    时间复杂度：O(n)
    空间复杂度：O(1)
    """
    @classmethod
    def removeElement(cls, nums: List[int], val: int) -> int:
        fast = slow = 0
        while fast < len(nums):##===================================
            if nums[fast] != val:
                nums[slow] = nums[fast]
                slow += 1
            # 当 fast 指针遇到要删除的元素时停止赋值
            # slow 指针停止移动, fast 指针继续前进
            fast += 1
        return slow##===================================
# 977. 有序数组的平方
#给你一个按 非递减顺序 排序的整数数组 nums，返回 每个数字的平方 组成的新数组，
# 要求也按 非递减顺序 排序。
class Solution:
    def sortedSquares(self, nums: List[int]) -> List[int]:
        n = len(nums)
        i,j,k = 0,n - 1,n - 1
        ans = [-1] * n
        while i <= j:##===================================
            lm = nums[i] ** 2
            rm = nums[j] ** 2
            if lm > rm:
                ans[k] = lm
                i += 1
            else:
                ans[k] = rm
                j -= 1
            k -= 1
        return ans








# 283. 移动零
# 数组nums，编写一个函数将所有0移动到末尾，同时保持非零元素的相对顺序。
# 请注意 ，必须在不复制数组的情况下原地对数组进行操作。
# 输入: nums = [0,1,0,3,12]输出: [1,3,12,0,0]
class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        slow = 0
        for fast in range(len(nums)):
            if nums[fast] != 0:
                nums[slow] = nums[fast]
                slow += 1
        for i in range(slow, len(nums)):
            nums[i] = 0
    #交换前后变量，避免补零
    def moveZeroes(self, nums: List[int]) -> None:
        slow, fast = 0, 0
        while fast < len(nums):
            if nums[fast] != 0:
                nums[slow], nums[fast] = nums[fast], nums[slow]
                slow += 1#保持[0, slow)区间是没有0的
            fast += 1
#941. 有效的山脉数组----从头到尾严格递增
class Solution:
    def validMountainArray(self, arr: List[int]) -> bool:
        left, right = 0, len(arr) - 1##===================================
        while left < len(arr) - 1 and arr[left + 1] > arr[left]:
            left += 1
        while right > 0 and arr[right - 1] > arr[right]:
            right -= 1
        return left == right  and right != 0  and left != len(arr) - 1
#
1095. 山脉数组中查找目标值
（这是一个 交互式问题 ）
返回能够使得 mountainArr.get(index) 等于 target 最小 的下标 index 值。
如果不存在这样的下标 index，就请返回 -1。
何为山脉数组？如果数组 A 是一个山脉数组的话，那它满足如下条件：
首先，A.length >= 3
其次，在 0 < i < A.length - 1 条件下，存在 i 使得：
A[0] < A[1] < ... A[i-1] < A[i]
A[i] > A[i+1] > ... > A[A.length - 1]
你将 不能直接访问该山脉数组，必须通过 MountainArray 接口来获取数据：
MountainArray.get(k) - 会返回数组中索引为k 的元素（下标从 0 开始）
MountainArray.length() - 会返回该数组的长度
def binary_search(mountain, target, l, r, key=lambda x: x):
    # target = key(target)####73 / 79 个通过的测试用例
    while l <= r:
        mid = (l + r) // 2
        cur = key(mountain.get(mid))
        if cur == target:
            return mid
        elif cur < target:
            l = mid + 1
        else:
            r = mid - 1
    return -1
class Solution:
    def findInMountainArray(self, target: int, mountain_arr: 'MountainArray') -> int:
        l, r = 0, mountain_arr.length() - 1
        while l < r:
            mid = (l + r) // 2
            if mountain_arr.get(mid) < mountain_arr.get(mid + 1):
                l = mid + 1
            else:
                r = mid
        # 先使用二分法找到数组的峰值。
        # 在峰值左边使用二分法寻找目标值。
        # 如果峰值左边没有目标值，那么使用二分法在峰值右边寻找目标值。
        peak = l
        index = binary_search(mountain_arr, target, 0, peak)##===================================
        if index != -1:
            return index
        index = binary_search(mountain_arr, target, peak+1, mountain_arr.length()-1, lambda x: -x)
        return index
##
# 75. 颜色分类
# 给定一个包含红色、白色和蓝色、共n个元素的数组 nums，原地对它们进行排序，
# 使得相同颜色的元素相邻，并按照红色、白色、蓝色顺序排列。
# 我们使用整数 0、 1 和 2 分别表示红色、白色和蓝色。
# 必须在不使用库的sort函数的情况下解决这个问题。
class Solution:
    def sortColors(self, nums: List[int]) -> None:
        left = cur = 0
        right = len(nums) - 1
        while cur<=right:#cur走过的表示已经排好位的, right走过的也是,
            if nums[cur] == 0:# 因此相遇并错开后可以结束
                nums[left], nums[cur] = nums[cur],nums[left]
                left += 1
                #cur位置在>=left的位置，因为小于left的都已经排序好了
                cur = max(cur,left)
            elif nums[cur] == 1:
                cur += 1
            else:
                nums[right], nums[cur] = nums[cur],nums[right]
                right -= 1
        return nums








# 922. 按奇偶排序数组II--------双指针
# 给定一个非负整数数组 nums，  nums 中一半整数是 奇数 ，一半整数是 偶数 。
# 对数组进行排序，以便当 nums[i] 为奇数时，i 也是 奇数 ；当 nums[i] 为偶数时， i 也是 偶数 。
# 你可以返回 任何满足上述条件的数组作为答案 。
# 输入：nums = [4,2,5,7]输出：[4,5,2,7]====解释：[4,7,2,5]，[2,5,4,7]，[2,7,4,5] 也会被接受。
class Solution:
    def sortArrayByParity(self, nums: List[int]) -> List[int]:
        return [num for num in nums if num%2==0]  +[num for num in nums if num%2==1]
class Solution:
    def sortArrayByParityII(self, nums: List[int]) -> List[int]:
        result = [0]*len(nums)
        evenIndex = 0
        oddIndex = 1
        for i in range(len(nums)):
            if nums[i] % 2: #奇数
                result[oddIndex] = nums[i]
                oddIndex += 2
            else: #偶数
                result[evenIndex] = nums[i]
                evenIndex += 2
        return result
#905. 按奇偶排序数组--------双指针
# 给你一个整数数组nums，所有偶数元素移动到数组的前面，后跟所有奇数元素。任一数组作为答案。
# 输入nums =[3,1,2,4]输出[2,4,3,1]#解释[4,2,3,1]、[2,4,1,3]和[4,2,1,3] 也会被视作正确答案
class Solution:
    def sortArrayByParity(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res, left, right = [0] * n, 0, n - 1
        for num in nums:
            if num % 2 == 0:#若奇数在前改为!=0##===================================
                res[left] = num
                left += 1
            else:
                res[right] = num
                right -= 1
        return res
# 165. 比较版本号----双指针
# 给你两个版本号 version1 和 version2 ，请你比较它们。
# 输入：version1 = "1.01", version2 = "1.001"
# 输出：0
# 解释：忽略前导零，"01" 和 "001" 都表示相同的整数 "1"
# 方法二：双指针
# 方法一需要存储分割后的修订号，为了优化空间复杂度，
# 我们可以在分割版本号的同时解析出修订号进行比较。
class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        n, m = len(version1), len(version2)
        i, j = 0, 0
        while i < n or j < m:
            x = 0
            while i < n and version1[i] != '.':
                x = x * 10 + ord(version1[i]) - ord('0')
                i += 1
            i += 1  # 跳过点号
            #
            #
            y = 0
            while j < m and version2[j] != '.':
                y = y * 10 + ord(version2[j]) - ord('0')
                j += 1
            j += 1  # 跳过点号
            if x != y:
                return 1 if x > y else -1
        return 0










##===================================
##===================================
##===================================
##===================================
#
##===================================
##===================================
##===================================
##===================================
#
#
#
#
#
#
#
#
def xxxxxxxx两数之和__两数之和__两数之和__():
    pass
# LCP 18. 早餐组合
class Solution:
    def breakfastNumber(self, staple, drinks, x: int) -> int:
        count = 0
        for row in staple:
            for element in drinks:
                if row+element <= x:
                    count+=1
        return count
        #  accum = [0]*(x+1)#形如[0,0,1,0,1,0]
        #  for v in staple:
        #      if v <= x:
        #          accum[v] += 1
        #  cnt = 0#意思是当前价格能买多少种主食
        #  #累加形式如[0,0,1,1,2,2],
        #  for i in range(1,len(accum)):
        #      cnt += accum[i]
        #      accum[i] = cnt
        #  #
        #  res = 0
        #  for v in drinks:
        #      if v < x:
        #          res += accum[x-v]
        #  return res % 1000000007
# 剑指 Offer 57. 和为s的两个数字#----排序-双指针法
# 递增排序的数组和数字s，查找两个数，它们的和正好是s。
# 如果有多对数字的和等于s，则输出任意一对即可。
# 输入nums=[2,7,11,15], target=9输出[2,7] 或者[7,2]
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        i, j = 0, len(nums) - 1
        while i < j:
            s = nums[i] + nums[j]
            if s > target:
                 j -= 1
            elif s < target:
                i += 1
            else:
                 return nums[i], nums[j]
        return []
#
#
# 1. 两数之和
# 给定一个整数数组 nums 和一个整数目标值 target，请你在该数组中找出 和为目标值 target  的那 两个 整数，并返回它们的数组下标。
# 你可以假设每种输入只会对应一个答案。但是，数组中同一个元素在答案里不能重复出现。
# 你可以按任意顺序返回答案。
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        result = []
        for i in range(len(nums)):
            oneNum = nums[i]
            twoNum  = target - oneNum
            if twoNum in nums:
                j = nums.index(twoNum)
                if i != j:
                    result.append(i)
                    result.append(j)
                    return result
167. 两数之和 II - 输入有序数组
输入：numbers = [2,7,11,15], target = 9
输出：[1,2]
解释：2 与 7 之和等于目标数 9 。因此 index1 = 1, index2 = 2 。返回 [1, 2]
class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        low, high = 0, len(numbers) - 1
        while low < high:
            total = numbers[low] + numbers[high]
            if total == target:
                return [low + 1, high + 1]
            elif total < target:
                low += 1
            else:
                high -= 1
        return [-1, -1]


#15. 三数之和====双指针====排序，遍历，三指针，主指针为当前索引，左指针从当前索引右侧向右，右指针从最右侧向左。
# 给你一个包含 n 个整数的数组 nums，判断 nums 中是否存在三个元素 a，b，c ，使得 a + b + c = 0 ？请你找出所有和为 0 且不重复的三元组。
# 注意：答案中不可以包含重复的三元组。
class Solution:
    def threeSum(self, nums):
        ans = []
        n = len(nums)
        nums.sort()
        for i in range(n):
            if nums[i] > 0:##===================================
                break
            if i > 0 and nums[i] == nums[i - 1]:##===================================
                continue

            left = i + 1
            right = n - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                if total > 0:
                    right -= 1
                elif total < 0:
                    left += 1
                else:
                    ans.append([nums[i], nums[left], nums[right]])
                    while left != right and nums[left] == nums[left + 1]: left += 1
                    while left != right and nums[right] == nums[right - 1]: right -= 1
                    left += 1
                    right -= 1
        return ans
#16. 最接近的三数之和
#整数数组nums和一个目标值target。请你从nums中选出三个整数，
# 使它们的和与target最接近，返回这三个数的和。
# 假定每组输入只存在恰好一个解。
# 输入：nums = [-1,2,1,-4], target = 1输出：2
# 解释：与 target 最接近的和是 2 (-1 + 2 + 1 = 2) 。
# 输入：nums = [0,0,0], target = 1输出：0
class Solution:#====双指针====排序，遍历
    def threeSumClosest(self, nums: List[int], target: int) -> int:
        nums.sort()
        n = len(nums)
        ans = nums[0] + nums[1] + nums[2];
        for i in range(n):
            left = i+1
            right = n-1
            while left < right:
                sum = nums[i] + nums[left] + nums[right]
                if(abs(target-sum) < abs(target-ans)):
                    ans = sum
                #
                if sum > target:
                    right -= 1
                elif sum < target:
                    left += 1
                else:
                    return ans
        return ans




# 18. 四数之和====双指针
# 给你一个由 n 个整数组成的数组 nums ，和一个目标值 target 。
# 请你找出并返回满足下述全部条件且不重复的四元组 [nums[a], nums[b], nums[c], nums[d]] （若两个四元组元素一一对应，则认为两个四元组重复）：
# 双指针法
class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        res = []
        for i in range(n):
            if i > 0 and nums[i] == nums[i - 1]:  ##===================================
                continue
            for k in range(i + 1, n):
                if k > i + 1 and nums[k] == nums[k - 1]:  ##===================================
                    continue

                p = k + 1
                q = n - 1
                while p < q:
                    if nums[i] + nums[k] + nums[p] + nums[q] > target:
                        q -= 1
                    elif nums[i] + nums[k] + nums[p] + nums[q] < target:
                        p += 1
                    else:
                        res.append([nums[i], nums[k], nums[p], nums[q]])
                        while p < q and nums[p] == nums[p + 1]: p += 1
                        while p < q and nums[q] == nums[q - 1]: q -= 1
                        p += 1
                        q -= 1
        return res
##===================================
##===================================
##===================================
##===================================
def xxxxxxxx____交易逆序对的总数_归并排序__合并两个有序数组__寻找两个正序数组的中位数__():
    pass


##LCR 170. 交易逆序对的总数
# #在股票交易中，如果前一天的股价高于后一天的股价，则可以认为存在一个「交易逆序对」
# 输入：record = [9, 7, 5, 4, 6]
# 输出：8
# 解释：交易中的逆序对为 (9, 7), (9, 5), (9, 4), (9, 6), (7, 5), (7, 4), (7, 6), (5, 4)。
class Solution:
    def mergeSort(self, record, tmp, l, r):
        if l >= r:
            return 0
        mid = (l + r) // 2
        inv_count = self.mergeSort(record, tmp, l, mid) + self.mergeSort(record, tmp, mid + 1, r)
        i, j, pos = l, mid + 1, l
        while i <= mid and j <= r:
            if record[i] <= record[j]:
                tmp[pos] = record[i]
                i += 1
                inv_count += (j - (mid + 1))##===================================
            else:
                tmp[pos] = record[j]
                j += 1
            pos += 1
        for k in range(i, mid + 1):
            tmp[pos] = record[k]
            inv_count += (j - (mid + 1))##===================================
            pos += 1
        for k in range(j, r + 1):
            tmp[pos] = record[k]
            pos += 1
        record[l:r+1] = tmp[l:r+1]
        return inv_count##===================================

    def reversePairs(self, record: List[int]) -> int:
        n = len(record)
        tmp = [0] * n
        return self.mergeSort(record, tmp, 0, n - 1)



####8888
####8888
####8888
####8888
# 88. 合并两个有序数组
# 给你两个按 非递减顺序 排列的整数数组 nums1 和 nums2，另有两个整数 m 和 n ，分别表示 nums1 和 nums2 中的元素数目。
# 请你 合并 nums2 到 nums1 中，使合并后的数组同样按 非递减顺序 排列。
        # 方法1： 直接合并，然后排序
        # nums1[m:] = nums2
        # nums1.sort()
        #
        #
        # 方法2：双指针法
        # 因为两个列表均已是有序，所以可以比较nums1和nums2的首端元素，将较小者插入到前面
class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        p1, p2 = 0, 0
        nums1_ = [nums1[i] for i in range(m)]
        i = 0
        while p1 <= m and p2 <= n:
            # 判断nums1是否已遍历完
            if p1 == m:
                nums1[m + p2:] = nums2[p2:]
                break
            # 判断nums2是否已遍历完
            elif p2 == n:
                nums1[n + p1:] = nums1_[p1:]
                break
            #
            #
            elif nums1_[p1] <= nums2[p2]:
                nums1[i] = nums1_[p1]
                p1, i = p1 + 1, i + 1
            else:
                nums1[i] = nums2[p2]
                p2, i = p2 + 1, i + 1



#剑指 Offer 41. 数据流中的中位数
# 如果从数据流中读出奇数个数值，那么中位数就是所有数值排序之后位于中间的数值。
# 如果从数据流中读出偶数个数值，那么中位数就是所有数值排序之后中间两个数的平均值。
# [2,3,4] 的中位数是 3
# [2,3] 的中位数是 (2 + 3) / 2 = 2.5
# 设计一个支持以下两种操作的数据结构：
# void addNum(int num) - 从数据流中添加一个整数到数据结构中。
# double findMedian() - 返回目前所有元素的中位数。
# 输入：
# ["MedianFinder","addNum","addNum","findMedian","addNum","findMedian"]
# [[],[1],[2],[],[3],[]]
# 输出：[null,null,null,1.50000,null,2.00000]
####给定一长N 的无序数组，对数组执行排序O(NlogN)，然后返回中间元素即可O(1)。
#
#
#借助堆可进一步优化时间复杂度。
# 建立一个小顶堆A和大顶堆B，各保存列表的一半元素，且规定：
# A保存较大的一半，B保存较小的一半，中位数可仅根据 A, B的堆顶元素计算得到
# #findMedian() 函数：
# 当m = n（N为偶数）：则中位数为 (A的堆顶元素  +B的堆顶元素 )/2
# 当m\n（NN为奇数）：则中位数为A的堆顶元素。
# 时间复杂度：
#         查找中位数O(1)：获取堆顶元素使用O(1)时间；
#         添加数字O(logN)：堆的插入和弹出操作使用O(logN)时间。
# 空间复杂度O(N)：其中N为数据流中的元素数量，小顶堆A和大顶堆B最多同时保存N个元素
# 代码：
# Python中heapq模块是小顶堆。实现大顶堆方法： 小顶堆的插入和弹出均将元素取反即可
from heapq import *
class MedianFinder:
    def __init__(self):#----小顶堆与大顶堆
        self.A = [] #小顶堆，保存较大的一半
        self.B = [] #大顶堆，保存较小的一半
    def addNum(self, num: int) -> None:
        if len(self.A) != len(self.B):
            heappush(self.B, -heappushpop(self.A, num))
        else:
            heappush(self.A, -heappushpop(self.B, -num))

    def findMedian(self) -> float:
        return self.A[0] if len(self.A) != len(self.B) \
                          else (self.A[0]-self.B[0])/2.0
# 时间复杂度：
#         查找中位数O(1)：获取堆顶元素使用O(1)时间；
#         添加数字O(logN)：堆的插入和弹出操作使用O(logN)时间。
# 空间复杂度O(N)：其中N为数据流中的元素数量，小顶堆A和大顶堆B最多同时保存N个元素




#4. 寻找两个正序数组的中位数
# 给定两个大小分别为m和n的正序（从小到大）数组nums1和nums2。
# 请你找出并返回这两个正序数组的中位数。
####算法的时间复杂度应该为 O(log (m+n)) 。
# 输入：nums1 = [1,3], nums2 = [2]输出：2.00000
# 解释：合并数组 = [1,2,3] ，中位数 2
# 输入：nums1 = [1,2], nums2 = [3,4]输出：2.50000
# 解释：合并数组 = [1,2,3,4] ，中位数 (2 + 3) / 2 = 2.5
class Solution:
    def findMedianSortedArrays(self, nums1, nums2):
        m = len(nums1)##===================================
        n = len(nums2)##===================================
        #
        p1, p2 = 0, 0
        nums1_ = [nums1[i] for i in range(m)]
        nums1 = [0]*(m+n)##===================================
        print(nums1_)
        i = 0
        while p1 <= m and p2 <= n:
            # 判断nums1是否已遍历完
            if p1 == m:
                nums1[m + p2:] = nums2[p2:]
                break
            # 判断nums2是否已遍历完
            elif p2 == n:
                nums1[n + p1:] = nums1_[p1:]
                break
            #
            #
            elif nums1_[p1] <= nums2[p2]:
                nums1[i] = nums1_[p1]
                p1, i = p1 + 1, i + 1
            else:
                nums1[i] = nums2[p2]
                p2, i = p2 + 1, i + 1
        #
        k = m+n
        f = k // 2
        if k % 2 == 0:
            return  (nums1[f-1] + nums1[f]) / 2
        elif k % 2 != 0:
            return  nums1[f]
# nums1 = [1,2]
# nums2 = [3,4]
# res = Solution().findMedianSortedArrays(nums1, nums2)
# print(res)
nums1 = [0,0,0,0,0]
nums2 = [-1,0,0,0,0,0,1]
res = Solution().findMedianSortedArrays(nums1, nums2)
print(res)
        """
        - 主要思路：要找到第 k (k>1) 小的元素，那么就取 pivot1 = nums1[k/2-1] 和 pivot2 = nums2[k/2-1] 进行比较
        - 这里的 "/" 表示整除
        - nums1 中小于等于 pivot1 的元素有 nums1[0 .. k/2-2] 共计 k/2-1 个
        - nums2 中小于等于 pivot2 的元素有 nums2[0 .. k/2-2] 共计 k/2-1 个
        - 取 pivot = min(pivot1, pivot2)，两个数组中小于等于 pivot 的元素共计不会超过 (k/2-1) + (k/2-1) <= k-2 个
        - 这样 pivot 本身最大也只能是第 k-1 小的元素
        - 如果 pivot = pivot1，那么 nums1[0 .. k/2-1] 都不可能是第 k 小的元素。把这些元素全部 "删除"，剩下的作为新的 nums1 数组
        - 如果 pivot = pivot2，那么 nums2[0 .. k/2-1] 都不可能是第 k 小的元素。把这些元素全部 "删除"，剩下的作为新的 nums2 数组
        - 由于我们 "删除" 了一些元素（这些元素都比第 k 小的元素要小），因此需要修改 k 的值，减去删除的数的个数
        """
        class Solution:
            def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
                def getKthElement(k):
                    index1, index2 = 0, 0
                    while True:
                        # 特殊情况
                        if index1 == m:
                            return nums2[index2 + k - 1]
                        if index2 == n:
                            return nums1[index1 + k - 1]
                        if k == 1:
                            return min(nums1[index1], nums2[index2])
                        # 正常情况
                        newIndex1 = min(index1 + k // 2 - 1, m - 1)
                        newIndex2 = min(index2 + k // 2 - 1, n - 1)
                        pivot1, pivot2 = nums1[newIndex1], nums2[newIndex2]
                        if pivot1 <= pivot2:
                            k -= newIndex1 - index1 + 1
                            index1 = newIndex1 + 1
                        else:
                            k -= newIndex2 - index2 + 1
                            index2 = newIndex2 + 1
                m, n = len(nums1), len(nums2)
                totalLength = m + n
                if totalLength % 2 == 1:
                    return getKthElement((totalLength  +1) //2)
                else:
                    return (getKthElement(totalLength//2) +
                            getKthElement(totalLength//2  +1)) / 2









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
def 数字数字1_______146LRU缓存__设计LFU缓存结构__():
    pass
# 146. LRU 缓存
# 请你设计并实现一个满足  LRU (最近最少使用) 缓存 约束的数据结构。
# 实现 LRUCache 类：
# LRUCache(int capacity) 以 正整数 作为容量 capacity 初始化 LRU 缓存##===================================
# int get(int key) 如果关键字 key 存在于缓存中，则返回关键字的值，否则返回 -1 。
# void put(int key, int value) 如果关键字 key 已经存在，则变更其数据值 value ；
# 如果不存在，则向缓存中插入该组 key-value 。
# 如果插入操作导致关键字数量超过 capacity ，则应该 逐出 最久未使用的关键字。##===================================
# 函数 get 和 put 必须以 O(1) 的平均时间复杂度运行。
# 输入["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"]
# [[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]]f正则表达式匹配
# 输出[null, null, null, 1, null, -1, null, -1, 3, 4]
# 解释
# LRUCache lRUCache = new LRUCache(2);
# lRUCache.put(1, 1); // 缓存是 {1=1}
# lRUCache.put(2, 2); // 缓存是 {1=1, 2=2}
# lRUCache.get(1);    // 返回 1
# lRUCache.put(3, 3); // 该操作会使得关键字 2 作废，缓存是 {1=1, 3=3}
# lRUCache.get(2);    // 返回 -1 (未找到)
# lRUCache.put(4, 4); // 该操作会使得关键字 1 作废，缓存是 {4=4, 3=3}
# lRUCache.get(1);    // 返回 -1 (未找到)
# lRUCache.get(3);    // 返回 3
# lRUCache.get(4);    // 返回 4
# 构建双向链表
class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.pre = None
        self.next = None
class Solution:
    def __init__(self):
        # 双向链表头尾
        self.size = 0
        self.head = None
        self.tail = None
        # 哈希表记录key值
        self.mp = dict()
    # 将节点插入表头函数
    def insertFirst(self, node: Node):
        node.pre = self.head
        node.next = self.head.next
        self.head.next.pre = node
        self.head.next = node

    # 移到表头函数
    def moveToHead(self, node: Node):
        # 已经到了表头
        if node.pre == self.head:
            return
        # 将节点断开，取出来
        node.pre.next = node.next
        node.next.pre = node.pre
        # 插入第一个前面
        self.insertFirst(node)##===================================

    # 删去表尾函数，最近最少使用
    def removeLast(self):
        # 哈希表去掉key
        self.mp.pop(self.tail.pre.key)
        # 断连该节点
        self.tail.pre.pre.next = self.tail;
        self.tail.pre = self.tail.pre.pre

    # 插入函数
    def set(self, key: int, val: int):
        # 没有见过这个key，新值加入
        if key not in self.mp:
            node = Node(key, val)
            self.mp[key] = node
            # 超出大小，移除最后一个
            if self.size <= 0:
                self.removeLast()##===================================
            # 大小还有剩余
            else:
                # 大小减1
                self.size -= 1
                # 加到链表头
            self.insertFirst(node);##===================================
            # 哈希表中已经有了，即链表里也已经有了
        else:
            self.mp[key].val = val
            # 访问过后，移到表头
            self.moveToHead(self.mp[key])##===================================

    # 获取数据函数
    def get(self, key: int) -> int:
        # 找不到返回-1
        res = -1
        # 哈希表中找到
        if key in self.mp:
            # 获取
            res = self.mp[key].val
            # 访问过后移到表头
            self.moveToHead(self.mp[key])
        return res

    def LRU(self, operators: List[List[int]], k: int) -> List[int]:
        res = []
        # 构建初始化连接
        # 链表剩余大小
        self.size = k
        self.head = Node(0, 0)
        self.tail = Node(0, 0)
        self.head.next = self.tail
        self.tail.pre = self.head
        # 遍历所有操作
        for i in range(len(operators)):
            op = operators[i]
            if op[0] == 1:
                # set操作
                self.set(op[1], op[2])##===================================
            else:
                # get操作
                res.append(self.get(op[1]))##===================================
        return res


# BM101 设计LFU缓存结构
# 描述
# 一个缓存结构需要实现如下功能。
# set(key, value)：将记录(key, value)插入该结构
# get(key)：返回key对应的value值
# 但是缓存结构中最多放K条记录，如果新的第K+1条记录要加入，就需要根据策略删掉一条记录，然后才能把新记录加入。这个策略为：在缓存结构的K条记录中，哪一个key从进入缓存结构的时刻开始，被调用set或者get的次数最少，就删掉这个key的记录；
# 如果调用次数最少的key有多个，上次调用发生最早的key被删除
import collections
class Node:
    def __init__(self, freq, key, val):
        self.freq = freq
        self.key = key
        self.val = val
class Solution:
    def __init__(self):
        # 记录剩余空间
        self.size = 0
        # key到双向链表节点的哈希表
        self.mp = dict()
        # 频率到链表的哈希表
        self.freq_mp = dict(collections.deque())
        # 记录当前最小频次
        self.min_freq = 0

    # 调用函数时更新频率或者val值
    def update(self, node: Node, key: int, value: int):
        # 找到频率
        freq = node.freq
        # 原频率中删除该节点
        self.freq_mp[freq].remove(node)
        # 哈希表中该频率已无节点，直接删除
        if len(self.freq_mp[freq]) == 0:
            self.freq_mp.pop(freq)
            # 若当前频率为最小，最小频率加1
            if self.min_freq == freq:
                self.min_freq += 1
        # 插入频率加一的双向链表表头，链表中对应：freq key value
        node = Node(freq + 1, key, value)
        if freq + 1 not in self.freq_mp:
            self.freq_mp[freq + 1] = collections.deque()
        self.freq_mp[freq + 1].appendleft(node)
        self.mp[key] = self.freq_mp[freq + 1][0]

    # set操作函数
    def set(self, key: int, value: int):
        # 在哈希表中找到key值
        if key in self.mp:
            # 若是哈希表中有，则更新值与频率
            self.update(self.mp[key], key, value)
        else:
            # 哈希表中没有，即链表中没有
            if self.size == 0:
                # 满容量取频率最低且最早的删掉
                oldnode = self.freq_mp[self.min_freq].pop()
                # 频率哈希表的链表中删除
                if len(self.freq_mp[self.min_freq]) == 0:
                    self.freq_mp.pop(self.min_freq)
                    # 链表哈希表中删除
                self.mp.pop(oldnode.key)
            # 若有空闲则直接加入，容量减1
            else:
                self.size -= 1
            # 最小频率置为1
            self.min_freq = 1
            node = Node(1, key, value)
            if 1 not in self.freq_mp:
                self.freq_mp[1] = collections.deque()
            self.freq_mp[1].appendleft(node)
            # 哈希表key值指向链表中该位置
            self.mp[key] = self.freq_mp[1][0]

    # get操作函数
    def get(self, key: int) -> int:
        res = -1
        # 查找哈希表
        if key in self.mp:
            node = self.mp[key]
            # 根据哈希表直接获取值
            res = node.val
            # 更新频率
            self.update(node, key, res)
        return res

    def LFU(self, operators: List[List[int]], k: int) -> List[int]:
        res = []
        # 构建初始化连接
        # 链表剩余大小
        self.size = k
        # 遍历所有操作
        for i in range(len(operators)):
            op = operators[i]
            if op[0] == 1:
                # set操作
                self.set(op[1], op[2])
            else:
                # get操作
                res.append(self.get(op[1]))
        return resnd(self.get(op[1]))
        return res


                # class LRUCache(collections.OrderedDict):
                #     def __init__(self, capacity: int):
                #         super().__init__()
                #         self.capacity = capacity
                #     def get(self, key: int) -> int:
                #         if key not in self:
                #             return -1
                #         self.move_to_end(key)
                #         return self[key]
                #
                #     def put(self, key: int, value: int) -> None:
                #         if key in self:
                #             self.move_to_end(key)
                #         self[key] = value
                #         if len(self) > self.capacity:
                #             self.popitem(last=False)
                # class DLinkedNode:
                #     def __init__(self, key=0, value=0):
                #         self.key = key
                #         self.value = value
                #         self.prev = None
                #         self.next = None
                # class LRUCache:
                #     def __init__(self, capacity: int):
                #         self.cache = dict()
                #         # 使用伪头部和伪尾部节点
                #         self.head = DLinkedNode()
                #         self.tail = DLinkedNode()
                #         self.head.next = self.tail
                #         self.tail.prev = self.head
                #         self.capacity = capacity
                #         self.size = 0
                #     def get(self, key: int) -> int:
                #         if key not in self.cache:
                #             return -1
                #         # 如果 key 存在，先通过哈希表定位，再移到头部
                #         node = self.cache[key]
                #         self.moveToHead(node)
                #         return node.value
                #
                #     def put(self, key: int, value: int) -> None:
                #         if key not in self.cache:
                #             # 如果 key 不存在，创建一个新的节点
                #             node = DLinkedNode(key, value)
                #             # 添加进哈希表
                #             self.cache[key] = node
                #             # 添加至双向链表的头部
                #             self.addToHead(node)
                #             self.size += 1
                #             if self.size > self.capacity:
                #                 # 如果超出容量，删除双向链表的尾部节点
                #                 removed = self.removeTail()
                #                 # 删除哈希表中对应的项
                #                 self.cache.pop(removed.key)
                #                 self.size -= 1
                #         else:
                #             # 如果 key 存在，先通过哈希表定位，再修改 value，并移到头部
                #             node = self.cache[key]
                #             node.value = value
                #             self.moveToHead(node)
                #
                #     def addToHead(self, node):
                #         node.prev = self.head
                #         node.next = self.head.next
                #         self.head.next.prev = node
                #         self.head.next = node
                #
                #     def removeNode(self, node):
                #         node.prev.next = node.next
                #         node.next.prev = node.prev
                #
                #     def moveToHead(self, node):
                #         self.removeNode(node)
                #         self.addToHead(node)
                #
                #     def removeTail(self):
                #         node = self.tail.prev
                #         self.removeNode(node)
                #         return node

####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================





####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
def 数字数字0______():
    pass
274. H 指数
给你一个整数数组 citations[i] 表示研究者的第 i 篇论文被引用的次数。计算并返回该研究者的h指数。
# 输入：citations = [3,0,6,1,5]
# 输出：3
# 解释：给定数组表示研究者总共有 5 篇论文，每篇论文相应的被引用了 3, 0, 6, 1, 5 次。
#      由于研究者有 3 篇论文每篇 至少 被引用了 3 次，其余两篇论文每篇被引用 不多于 3 次，所以她的 h 指数是 3。
class Solution:
    def hIndex(self, citations: List[int]) -> int:
        sorted_citation = sorted(citations, reverse = True)
        h = 0; i = 0; n = len(citations)
        while i < n and sorted_citation[i] > h:
            h += 1
            i += 1
        return h




def 数字数字1______():
    pass
#187. 重复的DNA序列
# DNA序列 由一系列核苷酸组成，缩写为 'A', 'C', 'G' 和 'T'.。
# 例如，"ACGAATTCCG" 是一个 DNA序列 。
# 在研究DNA 时，识别DNA中的重复序列非常有用。
# 给定DNA序列的字符串s，返回所有在DNA分子中出现不止一次的
# 长度为10的序列(子字符串)。你可以按任意顺序返回答案。
# 输入：s = "AAAAACCCCCAAAAACCCCCCAAAAAGGGTTT"
# 输出：["AAAAACCCCC","CCCCCAAAAA"]
# 输入：s = "AAAAAAAAAAAAA"
# 输出：["AAAAAAAAAA"]
# L = 10
class Solution:
    def findRepeatedDnaSequences(self, s: str) -> List[str]:
        ans = []
        cnt = defaultdict(int)
        for i in range(len(s) - L + 1):
            sub = s[i : i + L]
            cnt[sub] += 1
            if cnt[sub] == 2:
                ans.append(sub)
        return ans
#621. 任务调度器
# 然而，两个 相同种类 的任务之间必须有长度为整数 n 的冷却时间，
# 因此至少有连续 n 个单位时间内 CPU 在执行不同的任务，或者在待命状态。
# 你需要计算完成所有任务所需要的 最短时间 。
# 输入：tasks = ["A","A","A","B","B","B"], n = 2输出：8
# 解释：A -> B -> (待命) -> A -> B -> (待命) -> A -> B
#
#输入：tasks = ["A","A","A","B","B","B"], n = 0输出：6
# 解释：在这种情况下，任何大小为 6 的排列都可以满足要求，因为 n = 0
# ["A","A","A","B","B","B"]
# ["A","B","A","B","A","B"]
# ["B","B","B","A","A","A"]
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        d = {}
        for task in tasks:
            d[task] = d.get(task,0) + 1
        sortd = sorted(d.items(), key=lambda x:x[1], reverse=True)
        max_task_time = sortd[0][1]
        max_task_num = 0
        for task, cnt in sortd:
            if cnt == max_task_time:
                max_task_num += 1
            else:
                break
        res = max(len(tasks), (n+1)*(max_task_time-1)+max_task_num )
        return res
# 238. 除自身以外数组的乘积
#answer[i]等于 nums中除nums[i]之外其余各元素的乘积 。
# 输入: nums = [1,2,3,4]输出: [24,12,8,6]
# 输入: nums = [-1,1,0,-3,3]输出: [0,0,9,0,0]
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
         left_product = 1####[1,2,3,4]
         res = []   # 保存每个位置左边所有元素的积
         for i in range(len(nums)):
             res.append(left_product)
             left_product *= nums[i]
         print(res)####[1, 1, 2, 6]
         #
         right_product = 1
         for i in range(len(nums)-1,-1,-1):
             res[i] *= right_product  # 乘上每个位置右边所有元素的积
             right_product *= nums[i]
         return res




def 数字数字2__66加一__68文本左右对齐__Offer44数字序列中某一位的数字__Offer61扑克牌中的顺子__Offer62圆圈中最后剩下的数字__Offer64求1+2++n____():
    pass
#66加一
# 整数组成的非空数组所表示的非负整数，在该数的基础上加一。
# 最高位数字存放在数组的首位， 数组中元素只存储单个数字。
# 你可以假设除了整数 0 之外，这个整数不会以零开头。
# 输入：digits = [1,2,3]输出：[1,2,4]
# 解释：输入数组表示数字 123。
# 输入：digits = [4,3,2,1]输出：[4,3,2,2]
class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        n = len(digits)
        for i in range(n-1, -1, -1):
            if digits[i] != 9:
                digits[i] += 1
                for j in range(i+1, n):
                    digits[j] = 0
                return digits
        #digits中所有的元素均为 9
        return [1] + [0] * n
digits = [1,2,3]
print(Solution().plusOne(digits))
#68文本左右对齐
# 给定一个单词数组words和一个长度maxWidth，重新排版单词，
# 使其成为每行恰好有maxWidth 个字符，且左右两端对齐的文本。
# 你应该使用“贪心算法”来放置给定的单词；也就是说，尽可能多地往每行中放置单词。
# 必要时可用空格 ' ' 填充，使得每行恰好有 maxWidth 个字符。
# #
# 要求尽可能均匀分配单词间的空格数量。如果某一行单词间的空格不能均匀分配，则左侧放置的空格数要多于右侧的空格数。
# 文本的最后一行应为左对齐，且单词之间不插入额外的空格。
# 注意:
# 单词是指由非空格字符组成的字符序列。
# 每个单词的长度大于 0，小于等于 maxWidth。
# 输入单词数组 words 至少包含一个单词。
# 输入: words = ["This", "is", "an", "example", "of", "text",
#              "justification."], maxWidth = 16
# 输出:
[
   "This    is    an",
   "example  of text",
   "justification.  "
]
def blank(n: int) -> str:
    return ' ' * n
class Solution:
    def fullJustify(self, words: List[str], maxWidth: int) -> List[str]:
        ans = []
        right, n = 0, len(words)
        while True:
            left = right  # 当前行的第一个单词在 words 的位置
            sumLen = 0  # 统计这一行单词长度之和
            # 循环确定当前行可以放多少单词，注意单词之间应至少有一个空格
            while right < n and sumLen + len(words[right]) + right - left <= maxWidth:
                sumLen += len(words[right])
                right += 1

            # 当前行是最后一行：单词左对齐，且单词之间应只有一个空格，在行末填充剩余空格
            if right == n:
                s = " ".join(words[left:])
                ans.append(s + blank(maxWidth - len(s)))
                break

            numWords = right - left
            numSpaces = maxWidth - sumLen

            # 当前行只有一个单词：该单词左对齐，在行末填充空格
            if numWords == 1:
                ans.append(words[left] + blank(numSpaces))
                continue

            # 当前行不只一个单词
            avgSpaces = numSpaces // (numWords - 1)
            extraSpaces = numSpaces % (numWords - 1)
            s1 = blank(avgSpaces + 1).join(words[left:left + extraSpaces + 1])  # 拼接额外加一个空格的单词
            s2 = blank(avgSpaces).join(words[left + extraSpaces + 1:right])  # 拼接其余单词
            ans.append(s1 + blank(avgSpaces) + s2)
        return ans




#剑指 Offer44数字序列中某一位的数字
# 数字以0123456789101112131415…的格式序列化到一个字符序列中。
# 在这个序列中，第5位（从下标0开始计数）是5，第13位是1，第19位是4。
# 请写一个函数，求任意第n位对应的数字。
# 输入：n = 3输出：3
# 输入：n = 11输出：0
class Solution:
    def findNthDigit(self, n: int) -> int:
        digit, start, count = 1, 1, 9
        while n > count: # 1.
            n -= count
            start *= 10
            digit += 1
            count = 9 * start * digit
        num = start + (n - 1) // digit # 2.
        return int(str(num)[(n - 1) % digit])#3.
# class Solution:
#     def findNthDigit(self, n: int) -> int:
#         i = 1#从位数为1开始（即只选前十个数中的一个，即0~9）
#         while i * 10**i < n:# 看n是几位数
#             a=  i* 10**i
#             n += 10**i      # n之前的数需要补0，位数要加上
#             i += 1          # 每一轮位数提升
#         return int(str(n//i)[n%i]) # 取得该位的数值
##===================================
# 剑指 Offer62圆圈中最后剩下的数字
# 0,1,···,n-1这n个数字排成一个圆圈，从数字0开始，
# 每次从这个圆圈里删除第m个数字（删除后从下一个数字开始计数）。
# 求出这个圆圈里剩下的最后一个数字。
# 例如0、1、2、3、4这5个数字组成一个圆圈，从0开始每次删除第3个数字，
# 则删除的前4个数字依次是2、0、4、1，因此最后剩下的数字是3。
# 输入: n = 5, m = 3输出: 3
# 输入: n = 10, m = 17输出: 2
class Solution:#迭代----0(n)----
    def lastRemaining(self, n: int, m: int) -> int:
        f = 0
        for i in range(2, n + 1):
            f = (m + f) % i
        return f
##===================================
#剑指 Offer61扑克牌中的顺子__Offer62圆圈中最后剩下的数字__Offer64求1+2++n__
#从若干副扑克牌中随机抽5张牌，判断顺子，即这5张牌是不是连续的
#2～10为数字本身，A为1，J为11，Q为12，K为13，而大、小王为 0 ，
#可以看成任意数字。A 不能视为 14。
# 输入: [1,2,3,4,5]输出: True
# 输入: [0,0,1,2,5]输出: True
class Solution:
    def isStraight(self, nums: List[int]) -> bool:
        joker = 0
        nums.sort()#数组排序
        for i in range(4):
            if nums[i] == 0:
                joker += 1 # 统计大小王数量
            elif nums[i] == nums[i + 1]:
                return False#若有重复，提前返回 false
        return nums[4]-nums[joker] < 5#最大牌-最小牌<5则可构成顺子
##===================================
#剑指 Offer64求1+2++n
# 求 1+2+...+n ，要求不能使用乘除法、
#for、while、if、else、switch、case等关键字及条件判断语句（A?B:C）。
# 输入: n = 3输出: 6
# #方法一： 平均计算
# 问题： 此计算必须使用 乘除法 ，因此本方法不可取，直接排除。
# def sumNums(n):
#     return (1 + n) * n // 2
# 方法二： 迭代
# 问题：循环必须使用while或for，因此本方法不可取，直接排除。
# public int sumNums(int n) {
#     int res = 0;
#     for(int i = 1; i <= n; i++)
#         res += i;
#     return res;
# }
# 方法三： 递归
# 问题：终止条件需要使用 if ，因此本方法不可取。
# 思考：除了if和switch等判断语句外，是否有其他可用来终止递归？
# public int sumNums(int n) {
#     if(n == 1) return 1;
#     n += sumNums(n - 1);
#     return n;
# }
class Solution:
    def __init__(self):
        self.res = 0
    def sumNums(self, n: int) -> int:
        n > 1 and self.sumNums(n - 1)
        self.res += n
        return self.res








def 数字数字3__Offer20表示数值的字符串__Offer43为1_n整数中1出现的次数____():
    pass
# 剑指 Offer20表示数值的字符串
# 输入：s = "0"输出：true
# 输入：s = "e"输出：false
# 输入：s = "."输出：false
# 输入：s = "    .1  "输出：true
from enum import Enum
class Solution:
    def isNumber(self, s: str) -> bool:
        State = Enum("State", [
            "STATE_INITIAL",
            "STATE_INT_SIGN",
            "STATE_INTEGER",
            "STATE_POINT",
            "STATE_POINT_WITHOUT_INT",
            "STATE_FRACTION",
            "STATE_EXP",
            "STATE_EXP_SIGN",
            "STATE_EXP_NUMBER",
            "STATE_END"
        ])
        Chartype = Enum("Chartype", [
            "CHAR_NUMBER",
            "CHAR_EXP",
            "CHAR_POINT",
            "CHAR_SIGN",
            "CHAR_SPACE",
            "CHAR_ILLEGAL"
        ])
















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
#
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
def 定长__滑动窗口IIxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
def 定长__滑动窗口IIxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
def 定长__滑动窗口IIxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
def 定长__滑动窗口IIxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
####定长滑动窗口
#480. 滑动窗口中位数
# 中位数是有序序列最中间的那个数。如果序列的长度是偶数，则没有最中间的数；此时中位数是最中间的两个数的平均数。
# 例如：[2,3,4]，中位数是 3[2,3]，中位数是 (2 + 3) / 2 = 2.5
# 给你一个数组 nums， k的窗口从最左端滑动到最右端。窗口中有k个数，每次窗口向右移动1位。
# 你的任务是找出每次窗口移动后得到的新窗口中元素的中位数，并输出由它们组成的数组。
# 给出 nums = [1,3,-1,-3,5,3,6,7]，以及 k = 3。
class Solution:#栈
    def medianSlidingWindow(self, nums: List[int], k: int) -> List[float]:
        queue = []#from collections import deque
        n = len(nums)
        ans = []
        if n == 0:
            return []
        elif n == 1:
            return nums
        #
        #
        f = k // 2
        for i in range(0, n):
            if len(queue) == k:
                queue.pop(0)
            queue.append(nums[i])
            if len(queue) == k:
                wasn = sorted(queue)
                if k % 2 == 0:
                    ans.append((wasn[f-1] + wasn[f]) / 2)
                elif k % 2 != 0:
                    ans.append(wasn[f])
        return ans
# 窗口位置                      中位数
# ---------------               -----
# [1  3  -1] -3  5  3  6  7       1
#  1 [3  -1  -3] 5  3  6  7      -1
#  1  3 [-1  -3  5] 3  6  7      -1
#  1  3  -1 [-3  5  3] 6  7       3
#  1  3  -1  -3 [5  3  6] 7       5
#  1  3  -1  -3  5 [3  6  7]      6    ####因此，返回该滑动窗口的中位数数组 [1,-1,-1,3,5,6]。








#239滑动窗口最大值----单调递减队列
# 给你一个整数数组 nums，有一个大小为 k 的滑动窗口从数组的最左侧移动到数组的最右侧。
# 你只可以看到在滑动窗口内的 k 个数字。滑动窗口每次只向右移动一位。返回滑动窗口中的最大值。
# 思路：
# 利用单调栈可以一次遍历得到结果。
# 具体是构造单调递减栈，在窗口滑动过程中，移除递减栈中窗口外的元素，
# 同时将新来的元素与递减栈末尾比较，如果更大则不断移除递减栈中的元素，直到递减栈中的元素均大于新元素。
# ----这样对于每个窗口，返回当前递减栈中的第一个元素即可。
                                # class Solution:#----单调递减栈
                                #     def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
                                #         n = len(nums)
                                #         if n==0: return []
                                #         stack = []
                                #         maxv = float('-inf')
                                #         ans = []
                                #         for i in range(k):
                                #             while stack and nums[i] >= nums[stack[-1]]:  # 保证stack是一个单调递减栈
                                #                 stack.pop()
                                #             stack.append(i)  # stack并不是取k范围内最大值得索引，而是跟位置有关，每次只删除前边的更小值，不限制后边的。即后边来的更小的值也可以进stack。
                                #         ans.append(nums[stack[0]])
                                #         #
                                #         for i in range(k, n):
                                #             if stack[0] <= i-k:  # 窗口滑动，移除stack中窗口外的。
                                #                 stack.pop(0)
                                #             while stack and nums[i] >= nums[stack[-1]]:
                                #                 stack.pop()
                                #             stack.append(i)
                                #             ans.append(nums[stack[0]])
                                #         return ans
#剑指Offer 59 - I. 滑动窗口的最大值
#
# 239. 滑动窗口最大值
# 给你一个整数数组nums，有一个大小为k的滑动窗口从数组的最左侧移动到数组的最右侧。
# 你只可以看到在滑动窗口内的 k 个数字。滑动窗口每次只向右移动一位。
# 返回 滑动窗口中的最大值 。
#输入：nums = [1,3,-1,-3,5,3,6,7], k = 3
# 输出：[3,3,5,5,6,7]
import  collections
class Solution:#栈
    def maxSlidingWindow(self, nums, k: int):
        if len(nums) < 2:
            return nums
        queue = []#collections.deque()
        res = [0] * (len(nums)-k+1)
        for i in range(len(nums)):
            #保证从大到小 如果前面数小则需要依次弹出，直至满足要求
            while queue and nums[queue[-1]] <= nums[i]:
                queue.pop()##默认删除并返回最后一个元素
            queue.append(i)
            #
            #
            #判断队首值是否有效
            if queue[0]+k  <= i:
                queue.pop(0)
            #当窗口长度为k时，保存当前窗口中最大值
            if i-k+1 >=0:
                res[i-k+1] = nums[queue[0]]
        return res
##[1,3,-1,-3,5,3,6,7]
##滑动窗口的位置                最大值     第一位始终保留最大的值
#索引0 1   2   3  4  5  6  7
# ---------------               -----   ---
                                        # [0]
                                        # [1]
# [1  3  -1] -3  5  3  6  7       3     # [1, 2]
#  1 [3  -1  -3] 5  3  6  7       3     # [1, 2, 3]
#  1  3 [-1  -3  5] 3  6  7       5     # [4]
#  1  3  -1 [-3  5  3] 6  7       5     # [4, 5]
#  1  3  -1  -3 [5  3  6] 7       6     # [6]
#  1  3  -1  -3  5 [3  6  7]      7     # [7]


        ##新的答案
        from collections import deque
        from typing import List
        class Solution:
            def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
                que = deque()
                result = []
                for i, num in enumerate(nums):
                    if que and que[0] <= i - k:
                        que.popleft()

                    while que and nums[que[-1]] <= num:
                        que.pop()
                    que.append(i)

                    if i >= k - 1:
                        result.append(nums[que[0]])
                return result



## nums = [1,3,-1,-3,5,3,6,7]
## k = 3####[3, 3, 5, 5, 6, 7]
## print(Solution().maxSlidingWindow(nums,k))#[3, 3, 5, 5, 6, 7]
class Solution:##暴力
    def maxSlidingWindow(self, nums, k: int):
        res = []
        for i in range(len(nums)-k+1):
            maxValue = float("-inf")
            for j in range(i,i+k):
                if j>(len(nums)-1):
                    break
                maxValue = max(maxValue, nums[j])
            res.append(maxValue)
        return res
## nums = [1,3,-1,-3,5,3,6,7]
## k = 3
## print(Solution().maxSlidingWindow(nums,k))#[3, 3, 5, 5, 6, 7]
#
#
# class MyQueue:#----单调递减队列
#     def __init__(self):
#         self.queue = []#使用list来实现单调队列
#     # 每次弹出的时候，比较当前要弹出的数值是否等于队列出口元素的数值，如果相等则弹出。同时判断队列当前是否为空。
#     def pop(self, value):
#         if self.queue and self.queue[0]==value:
#             self.queue.pop(0)  # list.pop()时间复杂度为O(n),这里可以使用collections.deque()
#     #
#     #
#     # value大于入口元素值，将队列后端的值弹出，直到value小于等于队列入口元素值。这样就保持了----单调递减队列
#     def push(self, value):
#         while self.queue and self.queue[-1]<value:#----单调递减队列##===================================
#             self.queue.pop()
#         self.queue.append(value)
#     # 查询当前队列里的最大值 直接返回队列前端也就是front就可以了。
#     def front(self):
#         return self.queue[0]
# class Solution:
#     def maxSlidingWindow(self, nums, k: int):
#         que = MyQueue()
#         result = []
#         for i in range(k): #先将前k的元素放进队列
#             que.push(nums[i])
#         result.append(que.front())#result 记录前k的元素的最大值
#         #
#         #
#         for i in range(k, len(nums)):
#             que.pop(nums[i - k])#滑动窗口移除最前面元素##===================================
#             que.push(nums[i])#滑动窗口前加入最后面的元素##===================================
#             result.append(que.front())#记录对应的最大值
#         return result
# print(Solution().maxSlidingWindow([2,3,5,3,2], 3))  ####【5，5，5】




####定长滑动窗口：异位词##===================================##===================================##===================================##===================================
# 剑指 Offer II 014. 字符串中的变位词##===================================
# 题解：https://leetcode.cn/problems/MPnaiL/solution/by-flix-0h27/
# #
# 567. 字符串的排列##===================================
# 题解：https://leetcode.cn/problems/permutation-in-string/solution/by-flix-ix7f/
# 给你两个字符串s1和s2，写一个函数来判断s2 是否包含s1的排列。是返回true；否返回false 。
# 换句话说，s1 的排列之一是 s2 的 子串 。
# 输入：s1 = "ab" s2 = "eidbaooo"输出：true解释：s2 包含 s1 的排列之一 ("ba")
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        m, n = len(s1), len(s2)
        if m > n:
            return False
        cnt = collections.Counter(s1)   # 哈希表：记录需要匹配到的各个字符的数目
        need = m                        # 记录需要匹配到的字符总数【need=0表示匹配到了】
        #
        #
        for right in range(n):
            # 窗口右边界
            ch = s2[right]              # 窗口中新加入的字符
            if ch in cnt:               # 新加入的字符ch位于s1中
                if cnt[ch] > 0:         # 此时新加入窗口中的字符ch对need有影响
                    need -= 1
                cnt[ch] -= 1
            #
            #
            # 窗口左边界
            left = right - m
            if left >= 0:
                ch = s2[left]
                if ch in cnt:           # 刚滑出的字符位于s1中
                    if cnt[ch] >= 0:    # 此时滑出窗口的字符ch对need有影响
                        need += 1
                    cnt[ch] += 1
            if need == 0:               # 找到了一个满足题意的窗口
                return True
        return False
# 定长滑动窗口：异位词的位置##===================================##===================================##===================================##===================================
# 剑指 Offer II 015. 字符串中的所有变位词##===================================
# 题解：https://leetcode.cn/problems/VabMRr/solution/by-flix-octm/
#
# 438. 找到字符串中所有字母异位词##===================================
# 题解：https://leetcode.cn/problems/find-all-anagrams-in-a-string/solution/by-flix-s37y/
#输入: s = "cbaebabacd", p = "abc"输出: [0,6]
class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        n, m = len(s), len(p)
        if m > n:
            return []
        cnt = collections.Counter(p)                            # 哈希表：记录需要匹配到的各个字符的数目
        need = m                                                # 记录需要匹配到的字符总数【need=0表示匹配到了】
        #
        #
        res = []
        for right in range(n):
            # 窗口右边界
            ch = s[right]                                       # 窗口中新加入的字符
            if ch in cnt:                                       # 新加入的字符位于p中
                if cnt[ch] > 0:                                 # 此时新加入窗口中的字符对need有影响
                    need -= 1
                cnt[ch] -= 1
            #
            #
            # 窗口左边界
            left = right - m
            if left >= 0:
                ch = s[left]
                if ch in cnt:                                   # 刚滑出的字符位于p中
                    if cnt[ch] >= 0:                            # 此时滑出窗口的字符对need有影响
                        need += 1
                    cnt[ch] += 1
            if need == 0:                                       # 找到了一个满足题意的窗口，其左端点为right-m+1
                res.append(right-m+1)
        return res


#30. 串联所有单词的子串#----方法一：滑动窗口
# 给定一个字符串s和一些长度相同的单词words。
# 找出s中恰好可以由 words 中所有单词串联形成的子串的起始位置。
# 注意子串要与words 中的单词完全匹配，中间不能有其他字符 ，
# 但不需要考虑 words 中单词串联的顺序。
# # 输入s="barfoothefoobarman", words=["foo","bar"]输出[0,9]
# # 从索引 0 和 9 开始的子串分别是 "barfoo" 和 "foobar"
# # 输出的顺序不重要, [9,0] 也是有效答案。
class Solution:
    def findSubstring(self, s: str, words: List[str]) -> List[int]:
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
s = "barfoothefoobarman"
words = ["foo","bar"]
print(Solution().findSubstring(s,  words))
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
#
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
def 和__max__min__滑动窗口IIxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
#
2009. 使数组连续的最少操作数
整数数组nums。每一次操作中，你可以将nums中任意一个元素替换成任意整数。
如果nums满足以下条件，那么它是 连续的 ：
nums中所有元素都是互不相的。
nums中最大元素与最小元素的差等于nums.length-1 。
比方说，nums = [4, 2, 5, 3] 是 连续的 ，但是 nums = [1, 2, 3, 5, 6] 不是连续的 。
请你返回使 nums 连续 的 最少 操作次数。
输入：nums = [4,2,5,3]
输出：0
解释：nums 已经是连续的了。
输入：nums = [1,2,3,5,6]
输出：1
解释：一个可能的解是将最后一个元素变为 4 。
结果数组为 [1,2,3,5,4] ，是连续数组。
输入：nums = [1,10,100,1000]
输出：3
解释：一个可能的解是：
- 将第二个元素变为 2 。
- 将第三个元素变为 3 。
- 将第四个元素变为 4 。
结果数组为 [1,2,3,4] ，是连续数组。
class Solution:##方法一：去重 + 排序 + 滑动窗口
    def minOperations(self, nums: List[int]) -> int:
        n = len(nums)#5
        sortedUniqueNums = sorted((set(nums)))##[1, 2, 3, 5, 4]
        res = n
        j = 0
        for i, left in enumerate(sortedUniqueNums):
            right = left + n - 1
            while j < len(sortedUniqueNums) and sortedUniqueNums[j] <= right:
                res = min(res, n - (j - i + 1))
                j += 1
        return res
nums = [1,2,3,5,4]
print(Solution().minOperations(nums))
# 209. 长度最小的子数组##===================================
#给定一个含有 n 个正整数的数组和一个正整数 target 。
# 找出该数组中满足其和 ≥ target 的长度最小的 连续子数组 [numsl, numsl+1, ..., numsr-1, numsr] ，
# 并返回其长度。如果不存在符合条件的子数组，返回 0 。
        # class Solution:
        #     def minSubArrayLen(self, s: int, nums: List[int]) -> int:
        #         # 定义一个无限大的数
        #         res = float("inf")
        #         Sum = 0
        #         index = 0
        #         for i in range(len(nums)):
        #             Sum += nums[i]
        #             while Sum >= s:
        #                 res = min(res, i-index+1)
        #                 Sum -= nums[index]##===================================
        #                 index += 1##===================================
        #         return 0 if res==float("inf")    else res
class Solution:
    def minSubArrayLen(self, s: int, nums: List[int]) -> int:
        if not nums:
            return 0
        n = len(nums)
        ans = n + 1
        start, end = 0, 0
        total = 0
        while end < n:
            total += nums[end]
            while total >= s:
                ans = min(ans, end - start + 1)
                total -= nums[start]
                start += 1
            end += 1
        return 0 if ans == n + 1 else ans





# 剑指 Offer 57 - II. 和为s的连续正数序列
# #正整数target，输出所有和为target的连续正整数（至少含有两个数）。
# 序列的数字由小到大列
# 输入9  输出：[[2,3,4],[4,5]]
# 输入15  输出：[[1,2,3,4,5],[4,5,6],[7,8]]
class Solution:
    def findContinuousSequence(self, target: int) -> List[List[int]]:
        i = 1#滑动窗口的左边界
        j = 1#滑动窗口的右边界
        sum = 0#滑动窗口中数字的和
        res = []
        while i <= target//2:
            if sum == target:
                res.append(list(range(i,j)))
            if sum < target:
                sum += j
                j += 1#右边界向右移动
            elif sum >= target:
                sum -= i
                i += 1#左边界向右移动
        return res
        # while i <= target // 2:
        #     if sum < target:
        #         sum += j
        #         j += 1#右边界向右移动
        #     elif sum > target:
        #         sum -= i
        #         i += 1#左边界向右移动
        #     else:
        #         res.append(list(range(i, j)))
        #         sum -= i
        #         i += 1#左边界向右移动
        # return res
829. 连续整数求和
给定一个正整数 n，返回 连续正整数满足所有数字之和为 n 的组数 。
输入: n = 5
输出: 2
解释: 5 = 2 + 3，共有两组连续整数([5],[2,3])求和后为 5。
输入: n = 9
输出: 3
解释: 9 = 4 + 5 = 2 + 3 + 4
输入: n = 15
输出: 4
解释: 15 = 8 + 7 = 4 + 5 + 6 = 1 + 2 + 3 + 4 + 5
class Solution:##方法1：暴力法（考试面试是不行的哈）
    def consecutiveNumbersSum(self, N):
        ans = 0
        for start in range(1, N+1):
            target = N
            while target > 0:
                target -= start
                start += 1
            if target == 0:
                ans += 1
        return ans
class Solution:##方法二：数学
    def consecutiveNumbersSum(self, n: int) -> int:
        def isKConsecutive(n: int, k: int) -> bool:
            if k % 2:
                return n % k == 0
            return n % k and 2 * n % k == 0
        ans = 0
        k = 1
        while k * (k + 1) <= n * 2:
            if isKConsecutive(n, k):
                ans += 1
            k += 1
        return ans


#560. 和为 K 的子数组
# https://leetcode.cn/problems/subarray-sum-equals-k/solution/python3-by-wu-qiong-sheng-gao-de-qia-non-w6jw/
# 整数数组nums和整数k，该数组中和为k的连续子数组的个数
# 输入：nums = [1,1,1], k = 2输出：2
# 输入：nums = [1,2,3], k = 3输出：2
                class Solution:#----滑动窗口法
                    def subarraySum(self, nums: List[int], k: int) -> int:
                        # 定义一个无限大的数
                        # res = float("inf")
                        Sum = 0
                        index = -1
                        count = 0
                        for i in range(len(nums)):
                            Sum += nums[i]
                            while Sum >= k:
                                # res = min(res, i-index+1)
                                if Sum==k:
                                    count += 1
                                    index += 1
                                Sum -= nums[index]##===================================
                        return count##===================================
                # nums = [1,2,3]
                # k = 3
                nums = [1]
                k = 0
                res = Solution().subarraySum(nums,3)
                print(res)#0,但是leetcode为1,不知道什么鬼呀
####
class Solution:#----暴力解法
    def subarraySum(self, nums: List[int], k: int) -> int:
        count = 0#要求的连续子数组
        n = len(nums)
        #
        # for i in range(n):
        #     for j in range(i, n):
        #         if sum(nums[i:j + 1]) == k:
        #             count += 1
        # return count#时间复杂度是O(n^3),两层for循环，还有一层求和
        #
        for i in range(n):
            sum = 0
            for j in range(i, n):
                sum += nums[j]
                if sum == k:
                    count += 1
        return count
        class Solution:#----前缀和##===================================
            def subarraySum(self, nums: List[int], k: int) -> int:
                count = 0#要求的连续子数组
                n = len(nums)
                preSum = [0]
                # 求前缀和数组
                tmp = 0
                for i in range(n):
                    tmp += nums[i]
                    preSum.append(tmp)
                #
                # 求和为k的连续子数组，求i到j之间的和
                for i in range(1, n + 1):
                    for j in range(i, n + 1):
                        #preSum[j]-preSum[i-1]代表着在nums数组中，
                        #前j个数之和减去前i-1个数之和
                        if preSum[j] - preSum[i-1] == k:
                            count += 1
                return count
class Solution:#----前缀和##===================================
    def subarraySum(self, nums: List[int], k: int) -> int:
        n = len(nums)#要求的连续子数组
        dic = {0:1}
        sums = 0
        count = 0
        for numm in nums:
            sums+=numm
            count+=dic.get(sums-k,0)
            dic[sums]=dic.get(sums,0)+1
        return count
                # class Solution:
                #     def subarraySum(self, nums: List[int], k: int) -> int:
                #         count = 0#要求的连续子数组
                #         n = len(nums)
                #         preSums = collections.defaultdict(int)
                #         preSums[0] = 1
                #         presum = 0
                #         for i in range(n):
                #             presum += nums[i]
                #             # if preSums[presum - k] != 0:
                #             count += preSums[presum - k]  # 利用defaultdict的特性，当presum-k不存在时，返回的是0。这样避免了判断
                #             preSums[presum] += 1#给前缀和为presum的个数加1
                #         return count






# 904. 水果成篮----最长串##===================================
#你只有 两个 篮子，并且每个篮子只能装 单一类型 的水果。每个篮子能够装的水果总量没有限制。
# 你可以选择任意一棵树开始采摘，你必须从每棵树上恰好摘一个水果。采摘的水果应当符合篮子中的水果类型。
# 每采摘一次，你将会向右移动到下一棵树，并继续采摘。
# 一旦你走到某棵树前，但水果不符合篮子的水果类型，那么就必须停止采摘。
class Solution:
    def totalFruit(self, fruits) -> int:
        res = 0
        classMap = defaultdict(int)
        classCnt = 0
        i, j = 0, 0
        # 移动滑窗右边界
        for j in range(len(fruits)):#while j < len(fruits):
            # 判断当前是否满足条件
            ch = fruits[j]
            if classMap[ch] == 0:
                classCnt += 1
            classMap[ch] += 1
            #
            #
            # 若不满足条件，移动i
            while classCnt > 2:
                ch = fruits[i]
                if classMap[ch] == 1:
                    classCnt -= 1
                classMap[ch] -= 1
                i += 1
            #一旦满足条件，更新结果
            res = max(res, j-i+1)
        return res ####j+=1
fruits = [0,1,2,2]
print(Solution().totalFruit(fruits))#3


# 395. 至少有 K 个重复字符的最长子串
#给你一个字符串s 和一个整数k，请你找出s中的最长子串， 
# 要求该子串中的每一字符出现次数都不少于k。返回这一子串的长度。
# 输入：s = "aaabb", k = 3输出：3
# 解释：最长子串为 "aaa" ，其中 'a' 重复了 3 次。
# 输入：s = "ababbc", k = 2输出：5
# 解释：最长子串为"ababb"，'a' 重复了 2 次，'b' 重复了 3 次。
class Solution:
    def longestSubstring(self, s: str, k: int) -> int:
        sz = len(s)
        ans = 0#窗口内字符种类的上限
        for kind_limit in range(1, 27):
            total = 0#窗口内字符种类
            sat_total = 0#满足「次数不少于k」的，窗口内字符种类
            right = 0
            left = 0
            window = collections.defaultdict(int)
            while right < sz:
                window[s[right]] += 1
                if window[s[right]] == 1:
                    total += 1
                if window[s[right]] == k:
                    sat_total += 1
                #
                # 当窗口内字符种类数超过限制时，左边界收缩
                while total > kind_limit:
                    window[s[left]] -= 1
                    if window[s[left]] == 0:
                        total -= 1
                    if window[s[left]] == k - 1:
                        sat_total -= 1
                    left += 1
                # 窗口内字符种类 等于满足条件的字符种类时
                if total == sat_total:
                    ans = max(ans, right - left + 1)
                right += 1
        return ans
        # 3. 无重复字符的最长子串
        #给定一个字符串 s ，请你找出其中不含有重复字符的 最长子串 的长度。
        # 输入: s = "abcabcbb"输出: 3
        # 解释: 因为无重复字符的最长子串是 "abc"，所以其长度为 3。
        # 输入: s = "bbbbb"输出: 1
        # 解释: 因为无重复字符的最长子串是 "b"，所以其长度为 1。
        # 输入: s = "pwwkew"输出: 3
        # 解释: 因为无重复字符的最长子串是 "wke"，所以其长度为 3。
        # 时间复杂度：O(N)其中N是字符串的长度。左指针和右指针分别会遍历整个字符串一次
        # 空间复杂度：O(∣Σ∣)，其中Σ表示字符集的大小（即字符串中可以出现的字符）
        # class Solution:
        #     def lengthOfLongestSubstring(self, s: str) -> int:
        #         occ = []#哈希集合，记录每个字符是否出现过##===================================
        #         # occ = set()#哈希集合，记录每个字符是否出现过##===================================
        #         n = len(s)####6
        #         ans =  0
        #         #右指针初始值为-1，相当于在字符串的左边界的左侧，还没有开始移动
        #         rk = -1
        #         for i in range(n):
        #             if i != 0:
        #                 occ.remove(s[i-1])#左指针向右移动一格，移除一个字符
        #             while rk + 1 < n and s[rk+1] not in occ:
        #                 occ.append(s[rk + 1])#不断地移动右指针##===================================
        #                 # occ.add(s[rk + 1])#不断地移动右指针##===================================
        #                 rk += 1
        #             ans = max(ans, rk-i+1)#第i到rk个字符是一个最长的无重复字符子串
        #         return ans
        # nums = "pwwkew"
        # res = Solution().lengthOfLongestSubstring(nums)
        # print(res)#3
# 3. 无重复字符的最长子串
#给定一个字符串 s ，请你找出其中不含有重复字符的 最长子串 的长度。
# 输入: s = "abcabcbb"输出: 3
# 解释: 因为无重复字符的最长子串是 "abc"，所以其长度为 3。
class Solution:
    def maxLength(self , arr: List[int]) -> int:
        #哈希表记录窗口内非重复的数字
        mp = dict()
        res = 0
        left = 0
        #设置窗口左右边界
        for right in range(len(arr)):
            if arr[right] in mp:
                #窗口右移进入哈希表统计出现次数
                mp[arr[right]] += 1
            else:
                mp[arr[right]] = 1
            #出现次数大于1，则窗口内有重复
            while mp[arr[right]] > 1:
                #窗口左移，同时减去该数字的出现次数
                mp[arr[left]] -=1
                left += 1
            #维护子数组长度最大值
            res = max(res, right - left + 1)
        return res







#面试题 17.18. 最短超串##===================================
# 假设你有两个数组，一个长一个短，短的元素均不相同。##===================================
# 找到长数组中包含短数组所有的元素的最短子数组，其出现顺序无关紧要。##===================================
# 返回最短子数组的左端点和右端点，如有多个满足条件的子数组，返回左端点最小的一个
# 输入:big = [7,5,9,0,2,1,3,5,7,9,1,1,5,8,8,9,7]small = [1,5,9]输出: [7,10]
class Solution:
    def shortestSeq(self, big: List[int], small: List[int]) -> List[int]:
        if len(small) > len(big):
            return []
        cnt = collections.Counter(small)    # 哈希表：记录需要匹配到的各个元素的数目
        need = len(small)                   # 记录需要匹配到的元素总数【need=0表示匹配到了】
        #
        #
        n = len(big)
        res = []                           # 记录目标子数组的起始和结尾
        min_len = n + 1                    # 符合题意的最短字数组长度【初始化为一个不可能的较大值】
        left = right = 0                   # 滑动窗口的左右边界
        for right in range(n):
            # 窗口右边界右移一位
            num = big[right]               # 窗口中新加入的元素
            if num in cnt:                # 新加入的元素位于small中
                if cnt[num] > 0:          # 对当前元素num还有需求
                    need -= 1             # 此时新加入窗口中的元素num对need有影响
                cnt[num] -= 1
            #
            #
            # 窗口左边界持续右移
            while need == 0:                  # need=0，当前窗口完全覆盖了small
                if right - left + 1 < min_len:# 出现了更短的子数组
                    min_len = right - left + 1
                    res = [left, right]
                num = big[left]               # 窗口中要滑出的元素
                if num in cnt:                # 刚滑出的元素位于small中
                    if cnt[num] >= 0:         # 对当前元素num还有需求，或刚好无需求(其实此时只有=0的情况)
                        need += 1             # 此时滑出窗口的元素num会对need有影响
                    cnt[num] += 1
                left += 1                     # 窗口左边界+1
        return res
# 剑指 Offer II 017. 含有所有字符的最短字符串##===================================
# 题解：https://leetcode.cn/problems/M1oyTv/solution/by-flix-4bcr/##===================================
#
#
#76. 最小覆盖子串##===================================
# 给你s、t。返回s中涵盖t所有字符的最小子串。如果s中不存在涵盖t所有字符的子串，则返回空字符串
# 对于 t 中重复字符，我们寻找的子字符串中该字符数量必须不少于 t 中该字符数量。
# 如果 s 中存在这样的子串，我们保证它是唯一的答案。
# 输入：s = "ADOBECODEBANC", t = "ABC"输出："BANC"
# 输入：s = "a", t = "a"输出："a"
# 输入: s = "a", t = "aa"输出: ""解释: t 中两个字符 'a' 均应包含在 s 的子串中，，，，
#
#cnt[ch] 可以为负值，且负值表示当前窗口中的字符 chch 过多（多于目标字符 tt）。
#设定一个非负变量 needneed 表示在考虑了窗口中的全部元素后还需要匹配的总字符数目：
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ''
        cnt = collections.Counter(t)    # 哈希表：记录需要匹配到的各个元素的数目
        need = len(t)                   # 记录需要匹配到的字符总数【need=0表示匹配到了】
        #
        #
        n = len(s)
        start, end = 0, -1          # 记录目标子串s[start, end]的起始和结尾
        min_len = n + 1             # 符合题意的最短子串长度【初始化为一个不可能的较大值】
        left = right = 0            # 滑动窗口的左右边界
        for right in range(n):
            # 窗口右边界右移一位
            ch = s[right]               # 窗口中新加入的字符
            if ch in cnt:               # 新加入的字符位于t中
                if cnt[ch] > 0:         # 对当前字符ch还有需求
                    need -= 1           # 此时新加入窗口中的ch对need有影响
                cnt[ch] -= 1
            #
            #
            # 窗口左边界持续右移
            while need == 0:            # need=0，当前窗口完全覆盖了t
                if right - left + 1 < min_len:      # 出现了更短的子串
                    min_len = right-left+1
                    start, end = left, right
                ch = s[left]            # 窗口中要滑出的字符
                if ch in cnt:           # 刚滑出的字符位于t中
                    if cnt[ch] >= 0:    # 对当前字符ch还有需求，或刚好无需求(其实此时只有=0的情况)
                        need += 1       # 此时滑出窗口的ch会对need有影响
                    cnt[ch] += 1
                left += 1               # 窗口左边界+1
        return s[start: end+1]
# 为了降低复杂度，使用滑动窗口，窗口两端点分别滑动N的距离，时间复杂为O(N).
# 右端点先滑动，保证包含t，然后滑动左端点，直到再滑动就无法包含t了，此时记录长度。
# 下一步然后滑动右端点，直到刚好又包含t，此时再滑动左端点直到再滑动就无法包含t了，此时记录长度。
# 按此方法依次滑动左右端点，每次右端点移动保证包含，左端点移动保证刚好包含无浪费，记录长度，，，，
# 右端点移动再保证包含，然后左端点移动保证刚好无浪费，记录长度，依次往复直到结束。输出最短的长度。
class Solution:
    def minWindow(self, s: 'str', t: 'str') -> 'str':
        char2remain = {}  # remain代表还有几个字符没有满足，遗留问题的意思
        for ch in t:
            char2remain[ch] = char2remain.get(ch, 0) + 1
        #
        left = 0
        minv = float("inf")
        res = ""
        remain_cnt = len(t)
        for right in range(len(s)):
            if s[right] in char2remain:
                char2remain[s[right]] -= 1#满足一个char就消除一个
                if char2remain[s[right]] >= 0:#大于0之后消除才有意义,小于0的话是额外多的
                    remain_cnt -= 1
            #
            while remain_cnt == 0: #代表已经包含了t中的所有，开始移动左端点
                if minv > right - left:
                    minv = right - left
                    res = s[left:right + 1]
                if s[left] in char2remain:
                    char2remain[s[left]] += 1
                    if char2remain[s[left]] > 0:
                        remain_cnt += 1
                left += 1
        return res
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
#
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================



def 小顶堆__前K个__第k大__xxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
# 175.组合两个表
# 176.第二高的薪水
# 177.第N高的薪水
# 178.分数排名
# 180.连续出现的数字
# 181.超过经理收入的员工
# 182.查找重复的电子邮箱
# 183.从不订购的客户
# 184.部门工资最高的员工
# 185.部门工资前三高的员工
# 196.删除重复的电子邮箱
# 197.上升的温度
# 262.行程和用户
# 595.大的国家
# 596.超过5名学生的课
# 601.体育馆的人流量
# 620.有趣的电影
# 626.换座位
# 627.交换工资
#
#
#387. 字符串中的第一个唯一字符
#s，找到它的第一个不重复的字符，并返回它的索引。如果不存在，则返回-1 。
# 输入: s = "leetcode"输出: 0
# 输入: s = "loveleetcode"输出: 2
class Solution:
    def firstUniqChar(self, s: str) -> int:
        frequency = {}
        for c in s:
            frequency[c] = frequency.get(c, 0) + 1
        # frequency = collections.Counter(s)
        #
        for i, ch in enumerate(s):
            if frequency[ch] == 1:
                return i
        return -1
#
#
# 451. 根据字符出现频率排序
# 给定一个字符串 s ，根据字符出现的 频率 对其进行 降序排序 。
# 一个字符出现的 频率 是它出现在字符串中的次数。
# 返回 已排序的字符串 。如果有多个答案，返回其中任何一个。
# 输入: s = "cccaaa"
# 输出: "cccaaa"
# 解释: 'c'和'a'都出现三次。此外，"aaaccc"也是有效的答案。
# 注意"cacaca"是不正确的，因为相同的字母必须放在一起。
        # #思路一：直接排序
        # class Solution:
        #     def frequencySort(self, s: str) -> str:
        #         count = {}
        #         for c in s:
        #             count[c] = count.get(c, 0) + 1
        #         items = [(-val, key) for key, val in count.items()]
        #         #
        #         res = ""
        #         for val, key in sorted(items):
        #             res += key * (-val)
        #         return res#时间复杂度：O(n + klogk)空间复杂度：O(n)O(n)
#思路二：最大堆----#大顶堆
class Solution:
    def frequencySort(self, s: str) -> str:
        count = {}
        for c in s:
            count[c] = count.get(c, 0) + 1
        items = [(-val, key) for key, val in count.items()]
        #
        heapq.heapify(items)##===================================
        res = ""
        while items:
            val, key = heapq.heappop(items)##===================================
            res += key * (-val)
        return res#时间复杂度：O(n + klogk)空间复杂度：O(n)O(n)
class Solution:
    def frequencySort(self, s: str) -> str:
        # countFrequency = collections.defaultdict(int)
        # for i in s:
        #     countFrequency[i] += 1
        countFrequency = {}
        for c in s:
            countFrequency[c] = countFrequency.get(c, 0) + 1
        #
        lst = []
        heapq.heapify(lst)##===================================
        for i in countFrequency:
            for j in range(countFrequency[i]):
                heapq.heappush(lst, (-countFrequency[i], i))##===================================
        return ''.join([heapq.heappop(lst)[1] for _ in range(len(s))])##===================================
#
#
# 973. 最接近原点的 K 个点#----大顶堆
# 输入：points = [[1,3],[-2,2]], k = 1输出：[[-2,2]]
# (1, 3) 和原点之间的距离为 sqrt(10)，
# (-2, 2) 和原点之间的距离为 sqrt(8)，
# 由于 sqrt(8) < sqrt(10)，(-2, 2) 离原点更近。
# 我们只需要距离原点最近的 K = 1 个点，所以答案就是 [[-2,2]]。
        # class Solution:#方法一：排序
        #     def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        #         points.sort(key=lambda x: (x[0] ** 2 + x[1] ** 2))
        #         return points[:k]
# 方法二：大顶堆
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        q = [(-x**2  -y**2, i) for i, (x, y) in enumerate(points[:k])]
        #
        heapq.heapify(q)##===================================
        n = len(points)
        for i in range(k, n):
            x, y = points[i]
            dist = -x ** 2 - y ** 2
            heapq.heappushpop(q, (dist, i))##===================================
        ans = [points[identity] for (_, identity) in q]
        return ans
#
#
#剑指 Offer 40. 最小的k个数
# 输入整数数组 arr ，找出其中最小的 k 个数。
# 例如，输入4、5、1、6、2、7、3、8这8个数字，则最小的4个数字是1、2、3、4。
# 输入：arr = [3,2,1], k = 2输出：[1,2] 或者 [2,1]
# 输入：arr = [0,1,2,1], k = 1输出：[0]
class Solution:#方法一：排序O(nlogn)----O(logn)
    def getLeastNumbers(self, arr: List[int], k: int) -> List[int]:
        arr.sort()
        return arr[:k]
class Solution:#方法二：堆O(nlogk)----O(k)
    def getLeastNumbers(self, arr: List[int], k: int) -> List[int]:
        if k == 0:
            return list()
        hp = [-x for x in arr[:k]]
        heapq.heapify(hp)##===================================
        for i in range(k, len(arr)):
            if -hp[0] > arr[i]:
                heapq.heappop(hp)##===================================
                heapq.heappush(hp, -arr[i])##===================================
        ans = [-x for x in hp]
        return ans





# 192. 统计词频
# 写一个 bash 脚本以统计一个文本文件 words.txt 中每个单词出现的频率。
# words.txt只包括小写字母和 ' ' 。每个单词只由小写字母组成。
# 假设 words.txt 内容如下：
# the day is sunny the the
# the sunny is is
# 你的脚本应当输出（以词频降序排列）：
# the 4
# is 3
# sunny 2
# day 1
# python3 -c "a=open('words.txt').read().split();" \
#            "from collections import Counter;" \
#            "c=list(Counter(a).items());" \##===================================
#            "c.sort(key=lambda x:-x[1]);" \##===================================
#            "[print(x,y)for x,y in c]"
#692. 前K个高频单词
# 给定一个单词列表 words 和一个整数 k ，返回前 k 个出现次数最多的单词。
# 返回的答案应该按单词出现频率由高到低排序。如果不同的单词有相同出现频率， 按字典顺序 排序。
# 输入: words = ["i", "love", "leetcode", "i", "love", "coding"], k = 2输出: ["i", "love"]
# 解析: "i" 和 "love" 为出现次数最多的两个单词，均为2次。注意，按字母顺序 "i" 在 "love" 之前。
class Word:
    def __init__(self, word, cnt):
        self.word = word
        self.fre = cnt
    def __lt__(self, other):#True: self比other先淘汰
        if self.fre > other.cnt:#freq小的先弹出
            return False
        elif self.fre < other.cnt:
            return True
        else:
            return self.word > other.word#字典序大的先弹出
import heapq, collections
class Word:
    def __init__(self, word, fre):
        self.word = word
        self.fre = fre
    def __lt__(self, other):
        if self.fre != other.fre:
            return self.fre < other.fre
        return self.word > other.word
class Solution:#----#小顶堆k
    def topKFrequent(self, words: List[str], k: int) -> List[str]:
        freq = collections.Counter(words)
        #
        heap = []
        for word, fre in freq.items():
            heapq.heappush(heap, Word(word, fre))
            if len(heap) > k:
                heapq.heappop(heap)
        #
        # heap.sort(reverse=True)
        # return [x.word for x in heap]
        #
        res = []
        while heap:#先弹出的是频率较小的，结果要逆序
            res.append(heapq.heappop(heap).word)
        return res[::-1]#time: nlogn  # space: n




# 347. 前 K 个高频元素----#小顶堆k
# 给你一个整数数组nums和一个整数k ，请你返回其中出现频率前 k 高的元素。
# 输入: nums = [1,1,1,2,2,3], k = 2输出: [1,2]
# 输入: nums = [1], k = 1输出: [1]
class Solution:
    def topKFrequent(self, nums, k: int):
        import heapq#----权重优先级队列
        # 要统计元素出现频率
        map_ = {}  # nums[i]:对应出现的次数
        for i in range(len(nums)):
            map_[nums[i]] = map_.get(nums[i], 0) + 1
        #
        # 小顶堆k----heappop弹出最小值----
        pri_que = []  # 小顶堆
        # 用固定大小为k的小顶堆，扫面所有频率的数值#小顶堆##===================================##===================================
        for key, freq in map_.items():
            heapq.heappush(pri_que, (freq, key))##===================================
            if len(pri_que) > k:#堆的大小大于了K，则弹出保证堆的大小一直为k
                heapq.heappop(pri_que)
        #
        # 找出前K个高频元素，因为小顶堆先弹出的是最小的，所以倒叙来输出到数组##===================================##===================================
        result = [0] * k
        for i in range(k-1, -1, -1):
            result[i] = heapq.heappop(pri_que)[1]##===================================
        return result


                class Heap:
                    def __init__(self):
                        self.heap = []

                    def push(self, val):
                        self.heap.append(val)
                        self._sift_up(len(self.heap) - 1)

                    def pop(self):
                        if len(self.heap) == 0:
                            return None
                        if len(self.heap) == 1:
                            return self.heap.pop()

                        self.heap[0], self.heap[-1] = self.heap[-1], self.heap[0]
                        popped_val = self.heap.pop()
                        self._sift_down(0)
                        return popped_val

                    def _sift_up(self, idx):
                        parent_idx = (idx - 1) // 2
                        if parent_idx >= 0 and self.heap[idx] < self.heap[parent_idx]:
                            self.heap[idx], self.heap[parent_idx] = self.heap[parent_idx], self.heap[idx]
                            self._sift_up(parent_idx)

                    def _sift_down(self, idx):
                        left_child_idx = 2 * idx + 1
                        right_child_idx = 2 * idx + 2
                        smallest = idx

                        if left_child_idx < len(self.heap) and self.heap[left_child_idx] < self.heap[smallest]:
                            smallest = left_child_idx

                        if right_child_idx < len(self.heap) and self.heap[right_child_idx] < self.heap[smallest]:
                            smallest = right_child_idx

                        if smallest != idx:
                            self.heap[idx], self.heap[smallest] = self.heap[smallest], self.heap[idx]
                            self._sift_down(smallest)

                这个Heap类实现了一个最小堆，其中push方法将元素添加到堆中并保持堆的性质，pop方法弹出并返回堆中的最小元素。
                # Example usage:
                heap = Heap()
                heap.push(3)
                heap.push(2)
                heap.push(1)
                print(heap.pop())  # Output: 1
                print(heap.pop())  # Output: 2
                print(heap.pop())  # Output: 3
                class Solution:##===================================https://mp.weixin.qq.com/s/rF3qmqZTI5kH-x0w2wg9yQ
                    def findKthLargest(self, nums: List[int], k: int) -> int:
                        nums_len = len(nums)
                        # 1.构建大顶堆
                        for i in range(math.floor(nums_len / 2), -1, -1):
                            # 从第一个非叶子结点从下至上，从右至左调整结构
                            self.adjustHeap(nums, i, nums_len)
                        # 2.调整堆结构+交换堆顶元素与末尾元素
                        for i in range(nums_len - 1, nums_len - 1 - k, -1):
                            # 将堆顶元素与末尾元素进行交换
                            self.swap(nums, 0, i)
                            # 重新对堆进行调整
                            self.adjustHeap(nums, 0, i)
                        return nums[-k]

                    def adjustHeap(self, nums, i, nums_len):
                        '''
                            功能：交调整大顶堆（仅是调整过程，建立在大顶堆已构建的基础上）
                            @param nums        List 数组
                            @param i           int  索引1
                            @param nums_len    int  长度
                            @retusn
                        '''
                        left = 2 * i + 1  # i 的 左节点
                        right = 2 * i + 2  # i 的 右节点
                        largest = i  # 用于标记当前最大的节点值得索引，先取出当前元素i
                        # 比较 左节点 和 当前节点 的值
                        if left < nums_len and nums[left] > nums[largest]:
                            largest = left
                        # 比较 左节点 和 当前节点 的值
                        if right < nums_len and nums[right] > nums[largest]:
                            largest = right
                        # 将 当前节点 和 最大节点 交换，然后重新构建 堆
                        if largest != i:
                            self.swap(nums, i, largest)
                            self.adjustHeap(nums, largest, nums_len)

                    def swap(self, nums, a, b):
                        '''
                            功能：交换元素
                            @param nums List 数组
                            @param a    int  索引1
                            @param b    int  索引2
                            @retusn
                        '''
                        nums[a], nums[b] = nums[b], nums[a]

#414.第三大的数
# 返回此数组中第三大的数。如果不存在，则返回数组中最大的数。
# 输入：[3, 2, 1]输出：1解释：第三大的数是 1 。
# 输入：[1, 2]输出：2解释：第三大的数不存在, 所以返回最大的数2
class Solution:#----排序
    def thirdMax(self, nums: List[int]) -> int:
        nums.sort(reverse=True)
        diff = 1
        for i in range(1, len(nums)):
            if nums[i] != nums[i - 1]:
                diff += 1
                if diff == 3:  # 此时 nums[i] 就是第三大的数
                    return nums[i]
        return nums[0]#时间复杂度：O(n\logn)空间复杂度：O(logn)
#
#
# 剑指 Offer II 076. 数组中的第k大的数字
# 注意：本题与主站 215 题相同： https://leetcode-cn.com/problems/kth-largest-element-in-an-array/
#215. 数组中的第K个最大元素
#给定整数数组 nums 和整数 k，请返回数组中第 k 个最大的元素。
# 请注意，数组排序后的第k个最大的元素，而不是第k个不同的元素。
# 输入: [3,2,1,5,6,4], k = 2输出: 5
# 输入: [3,2,3,1,2,4,5,5,6], k = 4输出: 4
import heapq
class Solution:#小顶堆k
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = []
        for num in nums:
            # 如果堆长度没到k，无脑塞
            if len(heap) < k:
                heapq.heappush(heap, num)
            else:
                #heapq.heappush(heap, num)
                #heapq.heappop(heap)
                #如果长度到k了，且当前元素比堆顶要大，才加进去，
                # 当然要先把最小的pop出来再加----#反过来也可以
                if num > heap[0]:
                    heapq.heappush(heap, num)
                    heapq.heappop(heap)#反过来也可以
        return heap[0]####heapq.heappop(heap)
class Solution:#----小顶堆k
    def findKthLargest(self, nums: List[int], k: int) -> int:
        heap = []
        for num in nums:
            heapq.heappush(heap, num)
            if len(heap) > k:
               heapq.heappop(heap)
        return heap[0]####heapq.heappop(heap)
#
class Top_k:#----小顶堆k
    '''
    1. 可以不断插入新元素，但是只保存所有插入元素中最大的k个；
    2. 可以返回已保存元素中的最小值。
    '''
    def __init__(self, k):
        self.l = []
        self.min_v = None
        self.k = k
    def insert(self, x):
        if len(self.l) < self.k:
            self.l.append(x)
            self.min_v = min(self.l)
        else: # 长度已经等于k，插入需要判断，
            if x <= self.min_v:
                pass
            else:
                self.l.remove(self.min_v)
                self.l.append(x)
                self.min_v = min(self.l)
    def get_min(self):
        return self.min_v
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        top_k = Top_k(k)
        for num in nums:
            top_k.insert(num)
        return top_k.get_min()
#
class Solution:####类快排，大体和快排相同但做了适当优化##===================================##===================================
    def findKthLargest(self, nums: List[int], k: int) -> int:
        n = len(nums)
        def quick_find(start, end):
            nonlocal n
            pivot = start
            left, right = start, end

            while left < right:
                while left < right and nums[right] >= nums[pivot]: right -= 1#当前值大于nums[pivot]的值-继续往左找，直到发现小于的值
                while left < right and nums[left] <= nums[pivot]: left += 1
                nums[left], nums[right] = nums[right], nums[left]
            nums[pivot], nums[right] = nums[right], nums[pivot]#pivot左边的数都比nums[pivot]小。同理，右边的都比nums[pivot]大

            if right == n - k:
                return nums[right]      # 此时说明发现了第k大的数，返回
            elif right < n - k:
                return quick_find(right + 1, end)   # 说明第k大的数在右半边，只排右边的
            else:
                return quick_find(start, right - 1)     # 同理，只排左边的
        return quick_find(0, n - 1)
class Solution:  # 法一：基于快速排序的选择方法--法二：基于堆排序的选择方法##===================================##===================================
    def quickselect(self, nums, l, r, k):
        if l == r:
            return nums[k]
        partition = nums[l]
        i = l - 1
        j = r + 1
        while i < j:
            i += 1
            while nums[i] < partition:
                i += 1
            j -= 1
            while nums[j] > partition:
                j -= 1
            if i < j:
                nums[i], nums[j] = nums[j], nums[i]
        if k <= j:
            return self.quickselect(nums, l, j, k)
        else:
            return self.quickselect(nums, j + 1, r, k)
    def findKthLargest(self, nums: List[int], k: int) -> int:
        n = len(nums)
        return self.quickselect(nums, 0, n - 1, n - k)



#703. 数据流中的第 K 大元素
# 数据流中第k大元素的类。注意是排序后的第k大元素，不是第k个不同的元素。
# 请实现 KthLargest 类：
# KthLargest(int k, int[] nums) 使用整数 k 和整数流 nums 初始化对象。
# int add(int val) 将val插入数据流nums后，返回当前数据流中第k大的元素。
# 输入：["KthLargest", "add", "add", "add", "add", "add"]
# [[3, [4, 5, 8, 2]], [3], [5], [10], [9], [4]]
# 输出：[null, 4, 5, 5, 8, 8]
# 解释：
# KthLargest kthLargest = new KthLargest(3, [4, 5, 8, 2]);
# kthLargest.add(3);   // return 4
# kthLargest.add(5);   // return 5
# kthLargest.add(10);  // return 5
# kthLargest.add(9);   // return 8
# kthLargest.add(4);   // return 8
class KthLargest(object):
    def __init__(self, k, nums):
        self.k = k
        self.que = nums
        heapq.heapify(self.que)##===================================
    def add(self, val):
        heapq.heappush(self.que, val)##===================================
        while len(self.que) > self.k:
            heapq.heappop(self.que)##===================================
        return self.que[0]



# 347.前 K 个高频元素
# 力扣题目链接(opens new window)
#
# 给定一个非空的整数数组，返回其中出现频率前 k 高的元素。
#
# 示例 1:
#
# 输入: nums = [1,1,1,2,2,3], k = 2
# 输出: [1,2]
# 示例 2:
#
# 输入: nums = [1], k = 1
# 输出: [1]
# 时间复杂度：O(nlogk)
# 空间复杂度：O(n)
import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # 要统计元素出现频率
        map_ = {}  # nums[i]:对应出现的次数
        for i in range(len(nums)):
            map_[nums[i]] = map_.get(nums[i], 0) + 1

        # 对频率排序
        # 定义一个小顶堆，大小为k
        pri_que = []  # 小顶堆
        # 用固定大小为k的小顶堆，扫描所有频率的数值
        for key, freq in map_.items():
            heapq.heappush(pri_que, (freq, key))
            if len(pri_que) > k:  # 如果堆的大小大于了K，则队列弹出，保证堆的大小一直为k
                heapq.heappop(pri_que)

        # 找出前K个高频元素，因为小顶堆先弹出的是最小的，所以倒序来输出到数组
        result = [0] * k
        for i in range(k - 1, -1, -1):
            result[i] = heapq.heappop(pri_que)[1]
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
def 字符串____双指针xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
def 字符串____双指针xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
def 字符串____双指针xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
def 字符串____双指针xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
# 剑指 Offer 05. 替换空格
# 请实现一个函数，把字符串 s 中的每个空格替换成"%20"。
class Solution:
    def replaceSpace(self, s: str) -> str:
        counter = s.count(' ')
        res = list(s)##===================================
        res.extend([' '] * counter * 2)  # 一个空格就多拓展两个格子，1+2=3个位置存’%20‘
        # 原始字符串的末尾，拓展后的末尾
        left, right = len(s)-1, len(res) - 1##===================================
        while left >= 0:
            if res[left] != ' ':
                res[right] = res[left]
                right -= 1
            else:
                res[right - 2: right + 1] = '%20'  # [right - 2, right), 左闭右开
                right -= 3
            left -= 1
        return ''.join(res)




# 344. 反转字符串
# 编写一个函数，其作用是将输入的字符串反转过来。输入字符串以字符数组 s 的形式给出。
class Solution:
    def reverseString(self, s: List[str]) -> None:
        left, right = 0, len(s)-1
        # 该方法已经不需要判断奇偶数，经测试后时间空间复杂度比用 for i in range(right//2)更低
        # 推荐该写法，更加通俗易懂
        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1
#541. 反转字符串 II
# 给定一个字符串 s 和一个整数 k，从字符串开头算起，每计数至 2k 个字符，就反转这 2k 字符中的前 k 个字符。
# 如果剩余字符少于 k 个，则将剩余字符全部反转。
# 如果剩余字符小于 2k 但大于或等于 k 个，则反转前 k 个字符，其余字符保持原样。
#输入：s = "abcdefg", k = 2输出："bacdfeg"
#输入：s = "abcd", k = 2输出："bacd"
class Solution:
    def reverseStr(self, s: str, k: int) -> str:
        """
        1. 使用range(start, end, step)来确定需要调换的初始位置
        2. 对于字符串s = 'abc'，如果使用s[0:999] ===> 'abc'。字符串末尾如果超过最大长度，则会返回至字符串最后一个值，这个特性可以避免一些边界条件的处理。
        3. 用切片整体替换，而不是一个个替换.
        """
        def reverse_substring(text):
            left, right = 0, len(text) - 1##===================================
            while left < right:
                text[left], text[right] = text[right], text[left]
                left += 1
                right -= 1
            return text

        res = list(s)##===================================
        for cur in range(0, len(s), 2 * k):
            res[cur: cur + k] = reverse_substring(res[cur: cur + k])
        return ''.join(res)
# 557. 反转字符串中的单词 III
# #给定一个字符串 s ，你需要反转字符串中每个单词的字符顺序，同时仍保留空格和单词的初始顺序。
# 示例 1：
# 输入：s = "Let's take LeetCode contest"
# 输出："s'teL ekat edoCteeL tsetnoc"
# 示例 2:
# 输入： s = "Mr Ding"
# 输出："rM gniD"
class Solution(object):
    def reverseWords(self, s):
        a = s.split()
        c = []
        for i in range(len(a)):
            l, r = 0,len(a[i]) - 1
            b = list(a[i])
            while l < r:
                b[l],b[r] = b[r],b[l]
                l += 1
                r -= 1
            c.append(''.join(b))
        return ' '.join(c)
#     def reverseWords(self, s: str) -> str:
#         # words = s.split()  # 将字符串按空格分割成单词列表
#         # for i in range(len(words)):
#         #     words[i] = words[i][::-1]  # 反转每个单词
#         # return ' '.join(words)  # 将反转后的单词列表重新组合成字符串，单词之间以空格分隔
          ####
#         n = len(s)
#         fast = 0
#         while fast<n:
#             slow = fast
#             while fast<n and s[fast] != ' ':
#                 fast +=1
#             left = slow
#             right = fast-1
#             while left < right:
#                 s[left], s[right] = s[right], s[left]
#                 left += 1
#                 right -= 1
#             while fast<n and s[fast] != ' ':
#                 fast +=1
#         return s
####
####
# 58最后一个单词的长度----见id----
#
#
####
####
# 151. 翻转字符串里的单词
# 给你一个字符串 s ，逐个翻转字符串中的所有 单词 。
# 单词 是由非空格字符组成的字符串。s 中使用至少一个空格将字符串中的 单词 分隔开。
# 请你返回一个翻转 s 中单词顺序并用单个空格相连的字符串。
class Solution:
    # 1.去除多余的空格
    def trim_spaces(self, s):
        n = len(s)
        left = 0
        right = n - 1
        while left <= right and s[left] == ' ':  # 去除开头的空格
            left += 1
        while left <= right and s[right] == ' ':  # 去除结尾的空格
            right = right - 1
        tmp = []
        while left <= right:  # 去除单词中间多余的空格
            if s[left] != ' ':
                tmp.append(s[left])
            elif tmp[-1] != ' ': # 当前位置是空格，但是相邻的上一个位置不是空格，则该空格合理的
                tmp.append(s[left])
            left += 1
        return tmp
    # 2.翻转字符数组
    def reverse_string(self, nums, left, right):
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1
        return None
    #
    #
    # 3.翻转每个单词
    def reverse_each_word(self, nums):
        start = 0
        end = 0
        n = len(nums)
        while start < n:
            while end < n and nums[end] != ' ':
                end += 1
            self.reverse_string(nums, start, end - 1)
            start = end + 1
            end += 1
        return None
    # 4.翻转字符串里的单词
    def reverseWords(self, s):  # 测试用例："the sky is blue"
        l = self.trim_spaces(s)  # 输出：['t', 'h', 'e', ' ', 's', 'k', 'y', ' ', 'i', 's', ' ', 'b', 'l', 'u', 'e'
        self.reverse_string(l, 0, len(l) - 1)  # 输出：['e', 'u', 'l', 'b', ' ', 's', 'i', ' ', 'y', 'k', 's', ' ', 'e', 'h', 't']
        self.reverse_each_word(l)  # 输出：['b', 'l', 'u', 'e', ' ', 'i', 's', ' ', 's', 'k', 'y', ' ', 't', 'h', 'e']
        return ''.join(l)  # 输出：blue is sky the
####
####
# # BM83 字符串变形
# 题目主要信息：
# 将字符串大小写反转
# 将整个字符串的所有单词位置反转
# 具体做法：
# step 1：遍历字符串，遇到小写字母，转换成大写，遇到大写字母，转换成小写，遇到空格正常不变。
# step 2：第一次反转整个字符串，这样基本的单词逆序就有了，但是每个单词的字符也是逆的。
# step 3：再次遍历字符串，以每个空间为界，将每个单词反转回正常。
class Solution:
    def trans(self , s: str, n: int) -> str:
        if n==0:
            return s
        res = ""
        for i in range(n):
            #大小写转换
            if s[i] <= 'Z' and s[i] >= 'A':
                res += chr(ord(s[i]) - ord('A') + ord('a'))
            elif s[i] >= 'a' and s[i] <= 'z':
                res += chr(ord(s[i]) - ord('a') + ord('A'))
            else :
                #空格直接复制
                res+=s[i]
        #单词反序
        res = list(res.split(' '))[::-1]
        print(res)
        return ' '.join(res)

##===================================
##===================================

7. 整数反转
#给你一个 32 位的有符号整数 x ，返回将 x 中的数字部分反转后的结果。
如果反转后整数超过 32 位的有符号整数的范围 [−231,  231 − 1] ，就返回 0。
假设环境不允许存储 64 位整数（有符号或无符号）。
输入：x = 123
输出：321
输入：x = -123
输出：-321
class Solution:
    def reverse(self, x: int) -> int:
        INT_MIN, INT_MAX = -2**31, 2**31 - 1
        rev = 0
        while x != 0:
            # INT_MIN 也是一个负数，不能写成 rev < INT_MIN // 10
            if rev < INT_MIN // 10 + 1 or rev > INT_MAX // 10:
                return 0
            digit = x % 10
            # Python3 的取模运算在 x 为负数时也会返回 [0, 9) 以内的结果，因此这里需要进行特殊判断
            if x < 0 and digit > 0:
                digit -= 10
            # 同理，Python3 的整数除法在 x 为负数时会向下（更小的负数）取整，因此不能写成 x //= 10
            x = (x - digit) // 10
            rev = rev * 10 + digit
        return rev

#剑指 Offer 58 - II. 左旋转字符串
# # 方法一：可以使用切片方法
class Solution4:
    def reverseLeftWords(self, s: str, n: int) -> str:
        return s[n:] + s[0:n]
#方法四：考虑不能用切片的情况下，利用模+下标实现
class Solution4:
    def reverseLeftWords(self, s: str, n: int) -> str:
        new_s = ''
        for i in range(len(s)):
            j = (i+n)%len(s)
            new_s = new_s + s[j]
        return new_s
# # 方法二：也可以使用上文描述的方法，有些面试中不允许使用切片，那就使用上文作者提到的方法
# class Solution:
#     def reverseLeftWords(self, s: str, n: int) -> str:
#         s = list(s)##===================================
#         s[0:n] = list(reversed(s[0:n]))
#         s[n:] = list(reversed(s[n:]))
#         s.reverse()
#         return "".join(s)
# # 方法三：如果连reversed也不让使用，那么自己手写一个
# class Solution:
#     def reverseLeftWords(self, s: str, n: int) -> str:
#         def reverse_sub(lst, left, right):
#             while left < right:
#                 lst[left], lst[right] = lst[right], lst[left]
#                 left += 1
#                 right -= 1
#         res = list(s)##===================================
#         end = len(res) - 1
#         reverse_sub(res, 0, n - 1)
#         reverse_sub(res, n, end)
#         reverse_sub(res, 0, end)
#         return ''.join(res)




# #189. 轮转数组----右旋转----
# 给你一个数组，将数组中的元素向右轮转 k 个位置，其中 k 是非负数。
# 输入: nums = [1,2,3,4,5,6,7], k = 3输出: [5,6,7,1,2,3,4]
#=====向右轮转1步[7,1,2,3,4,5,6]#向右2步[6,7,1,2,3,4,5]# 向右3步[5,6,7,1,2,3,4]
# 在字符串：剑指Offer58-II.左旋转字符串 (opens new window)中，我们提到，如下步骤：
# 反转区间为前n的子串
# 反转区间为n到末尾的子串
# 反转整个字符串
#=====本题是右旋转，其实就是反转的顺序改动一下，优先反转整个字符串，步骤如下：
# 反转整个字符串
# 反转区间为前k的子串
# 反转区间为k到末尾的子串
# 需要注意的是，本题还有一个小陷阱，题目输入中，如果k大于nums.size了应该怎么办？
# 例如，1,2,3,4,5,6,7 如果右移动15次的话，是 7 1 2 3 4 5 6 。
# 所以其实就是右移 k % nums.size() 次，即：15 % 7 = 1
class Solution:
    def rotate(self, A: List[int], k: int) -> None:
        def reverse(i, j):
            while i < j:
                A[i], A[j] = A[j], A[i]
                i += 1
                j -= 1
        n = len(A)
        k %= n
        reverse(0, n - 1)
        reverse(0, k - 1)
        reverse(k, n - 1)
class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        # 方法1
        # for i in range(k):
        #     nums.insert(0, nums.pop())
        # 方法2
        # k = k % len(nums)
        # nums[:] = nums[-k:] + nums[:-k]
        # 方法3
        # print(nums[:], nums, nums == nums[:], id(nums), id(nums[:]), nums.reverse(), nums)
        def reverse(i, j):
            while i < j:
                nums[i], nums[j] = nums[j], nums[i]
                i += 1
                j -= 1
            return
        n = len(nums)
        k %= n
        reverse(0, n-1)
        reverse(0, k-1)
        reverse(k, n-1)
        # # 方法3：pythonic实现方式
        # length = len(nums)
        # k %= length
        # nums[:] = nums[::-1]
        # nums[:k] = nums[:k][::-1]
        # nums[k:] = nums[k:][::-1]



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
# def 字符串xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
#     pass
# def 字符串xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
#     pass
# def 字符串xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
#     pass
# def 字符串xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
#     pass
def 字符串xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx____2296设计一个文本编辑器_双向链表_____offer46把数字翻译成字符串__273整数转换英文表示__offer67把字符串转换成整数________():
    pass


2296设计一个文本编辑器
请你设计一个带光标的文本编辑器，它可以实现以下功能：
添加：在光标所在处添加文本。
删除：在光标所在处删除文本（模拟键盘的删除键）。
移动：将光标往左或者往右移动。
当删除文本时，只有光标左边的字符会被删除。光标会留在文本内，也就是说任意时候 0 <= cursor.position <= currentText.length 都成立。
请你实现 TextEditor 类：
TextEditor() 用空文本初始化对象。
void addText(string text) 将 text 添加到光标所在位置。添加完后光标在 text 的右边。
int deleteText(int k) 删除光标左边 k 个字符。返回实际删除的字符数目。
string cursorLeft(int k) 将光标向左移动 k 次。返回移动后光标左边 min(10, len) 个字符，其中 len 是光标左边的字符数目。
string cursorRight(int k) 将光标向右移动 k 次。返回移动后光标左边 min(10, len) 个字符，其中 len 是光标左边的字符数目。
class Node:# 手写
    __slots__ = 'prev', 'next', 'ch'
    def __init__(self, ch=''):
        self.prev = None
        self.next = None
        self.ch = ch
    # 在 self 后插入 node，并返回该 node
    def insert(self, node: 'Node') -> 'Node':
        node.prev = self
        node.next = self.next
        node.prev.next = node
        node.next.prev = node
        return node
    # 从链表中移除 self
    def remove(self) -> None:
        self.prev.next = self.next
        self.next.prev = self.prev
class TextEditor:
    def __init__(self):
        self.root = self.cur = Node()  # 哨兵节点
        self.root.prev = self.root
        self.root.next = self.root  # 初始化双向链表，下面判断节点的 next 若为 self.root，则表示 next 为空

    def addText(self, text: str) -> None:
        for ch in text:
            self.cur = self.cur.insert(Node(ch))

    def deleteText(self, k: int) -> int:
        k0 = k
        while k and self.cur != self.root:
            self.cur = self.cur.prev
            self.cur.next.remove()
            k -= 1
        return k0 - k

    def text(self) -> str:
        s = []
        k, cur = 10, self.cur
        while k and cur != self.root:
            s.append(cur.ch)
            cur = cur.prev
            k -= 1
        return ''.join(reversed(s))

    def cursorLeft(self, k: int) -> str:
        while k and self.cur != self.root:
            self.cur = self.cur.prev
            k -= 1
        return self.text()

    def cursorRight(self, k: int) -> str:
        while k and self.cur.next != self.root:
            self.cur = self.cur.next
            k -= 1
        return self.text()
# Your TextEditor object will be instantiated and called as such:
# obj = TextEditor()
# obj.addText(text)
# param_2 = obj.deleteText(k)
# param_3 = obj.cursorLeft(k)
# param_4 = obj.cursorRight(k)


#
#
#
#
# 剑指 Offer 46把数字翻译成字符串 #----类似于爬楼梯dp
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
class Solution:#----o(n)----o(1)
    def numDecodings(self, s: str) -> int:
        n = len(s)
        a, b, c = 0, 1, 0
        for i in range(1, n+1):
            c = 0
            if s[i-1] != '0':
                c += b
            if i > 1 and s[i-2] != '0'   and int(s[i-2:i]) <= 26:
                c += a
            a, b = b, c
        return c


273整数转换英文表示
将非负整数 num 转换为其对应的英文表示。
输入：num = 123
输出："One Hundred Twenty Three"
输入：num = 12345
输出："Twelve Thousand Three Hundred Forty Five"
输入：num = 1234567
输出："One Million Two Hundred Thirty Four Thousand Five Hundred Sixty Seven"
singles = ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine"]
teens = ["Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"]
tens = ["", "Ten", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]
thousands = ["", "Thousand", "Million", "Billion"]
class Solution:
    def numberToWords(self, num: int) -> str:
        if num == 0:
            return "Zero"
        def toEnglish(num: int) -> str:
            s = ""
            if num >= 100:
                s += singles[num // 100] + " Hundred "
                num %= 100
            if num >= 20:
                s += tens[num // 10] + " "
                num %= 10
            if 0 < num < 10:
                s += singles[num] + " "
            elif num >= 10:
                s += teens[num - 10] + " "
            return s
       ####
        s = ""
        unit = int(1e9)
        for i in range(3, -1, -1):
            curNum = num // unit
            if curNum:
                num -= curNum * unit
                s += toEnglish(curNum) + thousands[i] + " "##===================================
            unit //= 1000
        return s.strip()
num = 12345
print(Solution().numberToWords(num))
# 剑指 Offer 67把字符串转换成整数
#输入: "42"输出: 42
# 输入: "   -42"输出: -42
# 解释: 第一个非空白字符为 '-', 它是一个负号。
#      我们尽可能将负号与后面所有连续出现的数字组合起来，最后得到 -42 。
# 输入: "4193 with words"
# 输出: 4193
# 解释: 转换截止于数字 '3' ，因为它的下一个字符不为数字。
# 输入: "words and 987"
# 输出: 0
# 解释: 第一个非空字符是 'w', 但它不是数字或正、负号。
#      因此无法执行有效的转换。
# 输入: "-91283472332"
# 输出: -2147483648
# 解释: 数字 "-91283472332" 超过 32 位有符号整数范围。
#      因此返回 INT_MIN (−231) 。
class Solution:
    def strToInt(self, str: str) -> int:
        res, i, sign, length = 0, 0, 1, len(str)
        int_max, int_min, bndry = 2 ** 31 - 1, -2 ** 31, 2 ** 31 // 10
        if not str: return 0# 空字符串，提前返回
        while str[i] == ' ':
            i += 1
            if i == length: return 0 # 字符串全为空格，提前返回
        if str[i] == '-': sign = -1
        if str[i] in '+-': i += 1
        for c in str[i:]:
            if not '0' <= c <= '9' : break
            if res > bndry or res == bndry and c > '7':
                return int_max if sign == 1 else int_min
            res = 10 * res + ord(c) - ord('0')
        return sign * res
#
INT_MAX = 2 ** 31 - 1
INT_MIN = -2 ** 31
class Automaton:#----FSM状态机o(n)----o(1)
    def __init__(self):
        self.state = 'start'
        self.sign = 1
        self.ans = 0
        self.table = {
            'start': ['start', 'signed', 'in_number', 'end'],
            'signed': ['end', 'end', 'in_number', 'end'],
            'in_number': ['end', 'end', 'in_number', 'end'],
            'end': ['end', 'end', 'end', 'end'],
        }
    def get_col(self, c):
        if c.isspace():
            return 0
        if c == '+' or c == '-':
            return 1
        if c.isdigit():
            return 2
        return 3
    def get(self, c):
        self.state = self.table[self.state][self.get_col(c)]
        if self.state == 'in_number':
            self.ans = self.ans * 10 + int(c)
            self.ans = min(self.ans, INT_MAX) if self.sign == 1 \
                                     else min(self.ans, -INT_MIN)
        elif self.state == 'signed':
            self.sign = 1 if c == '+' else -1
class Solution:
    def strToInt(self, str: str) -> int:
        automaton = Automaton()
        for c in str:
            automaton.get(c)
        return automaton.sign * automaton.ans
#
#
#
#
#43. 字符串相乘
# 给定两个以字符串形式的非负整数num1和num2，返回乘积，
# 它们的乘积也表示为字符串形式。
# 注意：不能使用任何内置的BigInteger库将输入转换为整数。
# 输入: num1 = "2", num2 = "3"输出: "6"
# 输入: num1 = "123", num2 = "456"输出: "56088"
class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        if num1 == "0" or num2 == "0":
            return "0"
        m, n = len(num1), len(num2)
        ansArr = [0] * (m + n)
        for i in range(m-1, -1, -1):
            x = int(num1[i])
            for j in range(n - 1, -1, -1):
                ansArr[i + j + 1] += x * int(num2[j])

        for i in range(m + n - 1, 0, -1):
            ansArr[i - 1] += ansArr[i] // 10
            ansArr[i] %= 10

        index = 1 if ansArr[0] == 0    else 0
        ans = "".join(str(x) for x in ansArr[index:])
        return ans
        #
        class Solution:
            def multiply(self, num1: str, num2: str) -> str:
                if num1 == "0" or num2 == "0":
                    return "0"
                ans = "0"
                m, n = len(num1), len(num2)
                for i in range(n - 1, -1, -1):
                    add = 0
                    y = int(num2[i])
                    curr = ["0"] * (n - i - 1)
                    for j in range(m - 1, -1, -1):
                        product = int(num1[j]) * y + add
                        curr.append(str(product % 10))
                        add = product // 10
                    if add > 0:
                        curr.append(str(add))
                    curr = "".join(curr[::-1])
                    ans = self.addStrings(ans, curr)##===================================
                return ans
# 415. 字符串相加
#给定两个字符串形式的非负整数num1和num2，
# 计算它们的和并同样以字符串形式返回。
# 不能使用任何內建的用于处理大整数的库（比如BigInteger）
# 输入：num1 = "11", num2 = "123"输出："134"
# 输入：num1 = "456", num2 = "77"输出："533"
# 输入：num1 = "0", num2 = "0"输出："0"
class Solution:
    def addStrings(self, num1: str, num2: str) -> str:
        i, j = len(num1) - 1, len(num2) - 1
        add = 0
        ans = list()
        while i >= 0 or j >= 0 or add != 0:
            x = int(num1[i]) if i >= 0 else 0
            y = int(num2[j]) if j >= 0 else 0
            result = x + y + add
            ans.append(str(result % 10))
            add = result // 10
            i -= 1
            j -= 1
        return "".join(ans[::-1])
#
#
#
#
def 字符串xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx28实现strStr__2000反转单词前缀__14最长公共前缀__208实现前缀树Trie__211添加与搜索单词__648单词替换__745前缀和后缀搜索____():
    pass
# 2000反转单词前缀
# 输入：word = "abcdefd", ch = "d"
# 输出："dcbaefd"
class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        if not word or ch not in word:
            return  word
        idx = word.index(ch)+1
        return word[:idx][::-1]+word[idx:]
# 14最长公共前缀
#编写一个函数来查找字符串数组中的最长公共前缀。
# 如果不存在公共前缀，返回空字符串 ""。
# 输入：strs = ["flower","flow","flight"]输出："fl"
# 输入：strs = ["dog","racecar","car"]输出：""
# 方法一：横向扫描
class Solution:#----0（mn）----0（1）
    def longestCommonPrefix(self, strs: List[str]) -> str:
        if not strs:
            return ""
        prefix, count = strs[0], len(strs)
        for i in range(1, count):
            prefix = self.lcp(prefix, strs[i])
            if not prefix:
                break
        return prefix
    def lcp(self, str1, str2):
        length, index = min(len(str1), len(str2)), 0
        while index < length and str1[index] == str2[index]:
            index += 1
        return str1[:index]
                # # 方法二：纵向扫描#----0（mn）----0（1）
                # class Solution:
                #     def longestCommonPrefix(self, strs: List[str]) -> str:
                #         if not strs:
                #             return ""
                #
                #         length, count = len(strs[0]), len(strs)
                #         for i in range(length):
                #             c = strs[0][i]
                #             if any(  i == len(strs[j])
                #                      or strs[j][i] != c for j in range(1, count)):
                #                 return strs[0][:i]####为true均返回呀
                #         return strs[0]
class Solution:
    def longestCommonPrefix(self , strs: List[str]) -> str:
        n = len(strs)
        #空字符串数组
        if n == 0:
            return ""
        #遍历第一个字符串的长度
        for i in range(len(strs[0])):
            temp = strs[0][i]
            #遍历后续的字符串
            for j in range(1,n):
                #比较每个字符串该位置是否和第一个相同
                if i == len(strs[j]) or strs[j][i] != temp:
                    #不相同则结束
                    return strs[0][0:i]
        #后续字符串有整个字一个字符串的前缀
        return strs[0]
                #
                # 方法三：二分查找#----O(mnlogm)----O(1)
                class Solution:
                    def longestCommonPrefix(self, strs: List[str]) -> str:
                        def isCommonPrefix(length):
                            str0 = strs[0][:length]
                            count = len(strs)
                            return all(
                                       strs[i][:length] == str0 for i in range(1, count))
                        #
                        if not strs:
                            return ""
                        minLength = min(len(s) for s in strs)
                        low, high = 0, minLength
                        while low < high:
                            mid = (high - low + 1)//2 + low
                            if isCommonPrefix(mid):
                                low = mid
                            else:
                                high = mid - 1
                        return strs[0][:low]
                # 方法四：分治#----O(mn)----O(mlogn)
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
                s = ["flower","flow","flight"]
                res = Solution().longestCommonPrefix(s)
                print(res)#fl
## 208实现前缀树Trie##===================================
# Trie前缀树 是一种树形数据结构，用于高效地存储和检索字符串数据集中的键。多应用情景-例如自动补完和拼写检查。
# 请你实现 Trie 类：
# Trie() 初始化前缀树对象。
# void insert(String word) 向前缀树中插入字符串 word 。
# boolean search(String word) 如果字符串 word 在前缀树中，返回 true（即，在检索之前已经插入）；否则，返回 false 。
# boolean startsWith(String prefix) 如果之前已经插入的字符串 word 的前缀之一为 prefix ，返回 true ；否则，返回 false 。
# 输入
# ["Trie", "insert", "search", "search", "startsWith", "insert", "search"]
# [[], ["apple"], ["apple"], ["app"], ["app"], ["app"], ["app"]]
# 输出
# [null, null, true, false, true, null, true]
# 解释
# Trie trie = new Trie();
# trie.insert("apple");
# trie.search("apple");   // 返回 True
# trie.search("app");     // 返回 False
# trie.startsWith("app"); // 返回 True
# trie.insert("app");
# trie.search("app");     // 返回 True
class Trie:
    def __init__(self):
        self.children = [None] * 26
        self.isEnd = False
    def insert(self, word: str) -> None:
        node = self
        for ch in word:
            ch = ord(ch) - ord("a")
            if not node.children[ch]:
                node.children[ch] = Trie()
            node = node.children[ch]
        node.isEnd = True

    def searchPrefix(self, prefix: str) -> "Trie":
        node = self
        for ch in prefix:
            ch = ord(ch) - ord("a")
            if not node.children[ch]:
                return None
            node = node.children[ch]
        return node
    def search(self, word: str) -> bool:
        node = self.searchPrefix(word)
        return node is not None and node.isEnd
    def startsWith(self, prefix: str) -> bool:
        return self.searchPrefix(prefix) is not None
                # class TrieNode:
                #     def __init__(self):
                #         self.children = {}
                #         self.is_end_of_word = False
                # class Trie:
                #     def __init__(self):
                #         self.root = TrieNode()
                #     def insert(self, word):
                #         node = self.root
                #         for char in word:
                #             child = node.children.get(char)
                #             if child is None:
                #                 node.children[char] = TrieNode()
                #             node = node.children[char]
                #         node.is_end_of_word = True
                #
                #     def search(self, word):
                #         node = self.root
                #         for char in word:
                #             node = node.children.get(char)
                #             if node is None:
                #                 return False
                #         return node.is_end_of_word
                #     def startsWith(self, prefix):
                #         node = self.root
                #         for char in prefix:
                #             node = node.children.get(char)
                #             if node is None:
                #                 return False
                #         return True
                # # Your Trie object will be instantiated and called as such:
                # # obj = Trie()
                # # obj.insert(word)
                # # param_2 = obj.search(word)
                # # param_3 = obj.startsWith(prefix)
# 211添加与搜索单词 - 数据结构设计##===================================
# 实现词典类 WordDictionary ：
# WordDictionary() 初始化词典对象
# void addWord(word) 将 word 添加到数据结构中，之后可以对它进行匹配
# bool search(word) 如果数据结构中存在字符串与wor 匹配，则返回true；否则返回false。
#### word 中可能包含一些 '.' ，每个 . 都可以表示任何一个字母。
class TrieNode:
    def __init__(self):
        self.children = [None] * 26
        self.isEnd = False
    def insert(self, word: str) -> None:
        node = self
        for ch in word:
            ch = ord(ch) - ord('a')
            if not node.children[ch]:
                node.children[ch] = TrieNode()
            node = node.children[ch]
        node.isEnd = True
class WordDictionary:
    def __init__(self):
        self.trieRoot = TrieNode()
    def addWord(self, word: str) -> None:
        self.trieRoot.insert(word)
    def search(self, word: str) -> bool:
        def dfs(index: int, node: TrieNode) -> bool:
            if index == len(word):
                return node.isEnd
            ch = word[index]
            if ch != '.':
                child = node.children[ord(ch) - ord('a')]
                if child is not None and dfs(index + 1, child):
                    return True
            else:
                for child in node.children:
                    if child is not None and dfs(index + 1, child):
                        return True
            return False
        return dfs(0, self.trieRoot)
wordDictionary =  WordDictionary()
wordDictionary.addWord("bad")
wordDictionary.addWord("dad")
wordDictionary.addWord("mad")
print(wordDictionary.search("pad"))# // 返回 False
wordDictionary.search("bad")#  // 返回 True
wordDictionary.search(".ad")#  // 返回 True
wordDictionary.search("b..")#  // 返回 True


648单词替换
在英语中，我们有一个叫做词根(root) 的概念，可以词根 后面 添加其他一些词组成另一个较长的单词——我们称这个词为 继承词 (successor)。
例如，词根 help，跟随着 继承词 "ful"，可以形成新的单词 "helpful"。
现在，给定一个由许多 词根 组成的词典 dictionary 和一个用空格分隔单词形成的句子 sentence。
你需要将句子中的所有 继承词 用 词根 替换掉。如果 继承词 有许多可以形成它的 词根，则用 最短 的 词根 替换它。
你需要输出替换之后的句子。
输入：dictionary = ["cat","bat","rat"], sentence = "the cattle was rattled by the battery"
输出："the cat was rat by the bat"
输入：dictionary = ["a","b","c"], sentence = "aadsfasf absbs bbab cadsfafs"
输出："a a b c"
# class Solution:#3方法一：哈希集合
#     def replaceWords(self, dictionary: List[str], sentence: str) -> str:
#         dictionarySet = set(dictionary)
#         words = sentence.split(' ')
#         for i, word in enumerate(words):
#             for j in range(1, len(words) + 1):
#                 if word[:j] in dictionarySet:
#                     words[i] = word[:j]
#                     break
#         return ' '.join(words)
class Solution:##方法二：字典树
    def replaceWords(self, dictionary: List[str], sentence: str) -> str:
        trie = {}
        for word in dictionary:
            cur = trie
            for c in word:
                if c not in cur:
                    cur[c] = {}
                cur = cur[c]
            cur['#'] = {}
        print(trie)
        #{'c': {'a': {'t': {'#': {}}}},
        # 'b': {'a': {'t': {'#': {}}}},
        # 'r': {'a': {'t': {'#': {}}}}}
        words = sentence.split(' ')
        for i, word in enumerate(words):
            cur = trie
            for j, c in enumerate(word):
                if '#' in cur:
                    words[i] = word[:j]
                    break
                if c not in cur:
                    break
                cur = cur[c]
        return ' '.join(words)
# # 输入：dictionary = ["cat","bat","rat"], sentence = "the cattle was rattled by the battery"
# # 输出："the cat was rat by the bat"
# dictionary = ["cat","bat","rat"]
# sentence = "the cattle was rattled by the battery"
# print(Solution().replaceWords(dictionary,sentence))
##
# 输入：dictionary = ["a","b","c"], sentence = "aadsfasf absbs bbab cadsfafs"
# 输出："a a b c"
# dictionary = ["a","b","c"]
# sentence = "aadsfasf absbs bbab cadsfafs"
# print(Solution().replaceWords(dictionary,sentence))

# 745前缀和后缀搜索
# #设计一个包含一些单词的特殊词典，并能够通过前缀和后缀来检索单词。
# 实现 WordFilter 类：
# WordFilter(string[] words) 使用词典中的单词 words 初始化对象。
# f(string pref, string suff) 返回词典中具有前缀 prefix 和后缀 suff 的单词的下标。如果存在不止一个满足要求的下标，返回其中 最大的下标 。如果不存在这样的单词，返回 -1 。
# WordFilter wordFilter = new WordFilter(["apple"]);
# wordFilter.f("a", "e"); // 返回 0 ，因为下标为 0 的单词：前缀 prefix = "a" 且 后缀 suff = "e" 。
class WordFilter:
    def __init__(self, words: List[str]):
        self.trie = {}
        self.weightKey = ('#', '#')
        for i, word in enumerate(words):
            cur = self.trie
            m = len(word)
            for j in range(m):
                tmp = cur
                for k in range(j, m):
                    key = (word[k], '#')
                    if key not in tmp:
                        tmp[key] = {}
                    tmp = tmp[key]
                    tmp[self.weightKey] = i
                tmp = cur
                for k in range(j, m):
                    key = ('#', word[-k - 1])
                    if key not in tmp:
                        tmp[key] = {}
                    tmp = tmp[key]
                    tmp[self.weightKey] = i
                key = (word[j], word[-j - 1])
                if key not in cur:
                    cur[key] = {}
                cur = cur[key]
                cur[self.weightKey] = i
    def f(self, pref: str, suff: str) -> int:
        cur = self.trie
        for key in zip_longest(pref, suff[::-1], fillvalue='#'):
            if key not in cur:
                return -1
            cur = cur[key]
        return cur[self.weightKey]
# Your WordFilter object will be instantiated and called as such:
# obj = WordFilter(words)
# param_1 = obj.f(pref,suff)


def 字符串xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx________28实现strStr_找出字符串中第一个匹配项的下标__686重复叠加字符串匹配__459重复的子字符串______():
    pass


28实现strStr_找出字符串中第一个匹配项的下标--
给你两个字符串haystack和needle，请你在haystack字符串中找出needle字符串
出现的第一个位置（下标从0开始）。如果不存在，则返回  -1 。
说明：
当needle是空字符串时，我们应当返回什么值呢？这是一个在面试中很好的问题。
对于本题而言，当needle是空字符串时返0。这与C语言的strstr()以及Java的indexOf()定义相符。
#
两个字符串haystack和needle，请你在haystack字符串中找出needle字符串的第一个匹配项的下标（下标从 0 开始）。
如果 needle 不是 haystack 的一部分，则返回  -1 。
输入：haystack = "sadbutsad", needle = "sad"
输出：0
解释："sad" 在下标 0 和 6 处匹配0。第一个匹配项的下标是0，所以返回0。
输入：haystack = "leetcode", needle = "leeto"
输出：-1
解释："leeto" 没有在 "leetcode" 中出现，所以返回 -1 。
class Solution(object):  # 暴力解法：
    def strStr(self, haystack: str, needle: str) -> int:
        m, n = len(haystack), len(needle)
        for i in range(m):
            if haystack[i:i + n] == needle:
                return i
        return -1
class Solution:  # 方法一前缀表统一减一O(n)----O(n)
    def strStr(self, haystack: str, needle: str) -> int:
        a = len(needle)  # 6
        b = len(haystack)  # 10
        if a == 0:
            return 0
        next = self.getnext(a, needle)  ##===================================
        print(next)  # [-1, 0, -1, 0, 1, -1]##===================================
        p = -1
        for j in range(b):  # j==0  1  2  3  4  5    6  7  8  9
            while p >= 0 and needle[p + 1] != haystack[j]:
                p = next[p]  # p==0  1  2  3  4  1=2  3  4  5
            #X
            #
            if needle[p + 1] == haystack[j]:
                p += 1
            if p == a - 1:
                return j - a + 1
        return -1
    def getnext(self, a, needle):  # 6  "aabaaf"
        next = ['' for i in range(a)]  # 6==['', '', '', '', '', '']
        k = -1
        next[0] = k
        for i in range(1, len(needle)):  # i--====1--2--3--4--5##===================================
            while (k > -1 and needle[k + 1] != needle[i]):
                k = next[k]
            if needle[k + 1] == needle[i]:  # i--====1--2--3--4--5##===================================
                k += 1  # k==-1  0  -1  0  1  0=-1
            next[i] = k  # next==[-1  0  -1  0  1  -1]
        return next
                    class Solution:  # 方法二前缀表统一不减一O(n)----O(n)
                        def strStr(self, haystack: str, needle: str) -> int:
                            a = len(needle)  # 6
                            b = len(haystack)  # 10
                            if a == 0:
                                return 0
                            i = j = 0
                            next = self.getnext(a, needle)  # 6  "aabaaf"##===================================
                            print(next)  # [-1, 0, 1, 0, 1, 2]##===================================
                            while (i < b and j < a):
                                if j == -1 or needle[j] == haystack[i]:
                                    i += 1  # i==0  1  2  3  4  5    6  7  8  9
                                    j += 1  # j==0  1  2  3  4  5=2  3  4  5  6
                                else:
                                    j = next[j]
                            #
                            #
                            if j == a:
                                return i - j
                            else:
                                return -1

                        def getnext(self, a, needle):  # 6  "aabaaf"
                            next = ['' for i in range(a)]  # 6==['', '', '', '', '', '']
                            j = 0
                            k = -1
                            next[0] = k
                            while (j < a - 1):  # 5==0-1-2-3-4
                                if k == -1 or needle[k] == needle[j]:
                                    k += 1
                                    j += 1
                                    next[j] = k
                                else:  # j==0  1  2        3  4  5
                                    k = next[k]  # k==-1  0  1=0=-1  0  1  2
                            return next  # next==[-1  0  1       0  1  2]
haystack = "aabaabaafa"
needle = "aabaaf"
print(Solution().strStr(haystack, needle))  # 3


686重复叠加字符串匹配
给定两个字符串 a 和 b，寻找重复叠加字符串 a 的最小次数，使得字符串 b 成为叠加后的字符串 a 的子串，如果不存在则返回 -1。
注意：字符串 "abc" 重复叠加 0 次是 ""，重复叠加 1 次是 "abc"，重复叠加 2 次是 "abcabc"。
输入：a = "abcd", b = "cdabcdab"
输出：3
解释：a 重复叠加三遍后为 "abcdabcdabcd", 此时 b 是其子串。
输入：a = "a", b = "aa"
输出：2
输入：a = "a", b = "a"
输出：1
输入：a = "abc", b = "wxyz"
输出：-1
我们首先确定 aaa 最多叠加次数，记n1 = len(a),n2 = len(b) 那么最理想的情况是aaa复制 n2/n1n2 / n1n2/n1 向上取整 k = (n2 + n1 - 1) // n1，如 aaa = "abcd" bbb = "abcdabc" sss = "abcdabcd"
最差情况下 bbb 恰好从 aaa 最后一个字符开始 如 aaa = "abcd" bbb = "dabcdabc" 那么aaa必须复制3份 sss = "abcdabcdabcd"才可以匹配bbb，也就是k+1 k + 1k+1次，再多复制没有意义，等于放弃从第一份 a 开始匹配
接下来问题转化为在主串s=(k+1)∗as=(k + 1) *as=(k+1)∗a中寻找子串bbb问题，套用kmpkmpkmp即可
首次找到匹配位置时，如果此时下标还未到达最后一份aaa，返回kkk，否则中了最差的情况，需要k+1k + 1k+1份aaa，当起始匹配位置来到第二份aaa时即可返回-1，后续不可能匹配的上
class Solution:
    def repeatedStringMatch(self, a: str, b: str) -> int:
        def calc_next(p):
            m = len(p)
            next = [0] * m
            c = 0
            for i in range(1,m):
                v = p[i]
                while c and v != p[c]:
                    c = next[c - 1]
                if v == p[c]:
                    c += 1
                next[i] = c
            return next
        next = calc_next(b)##===================================
        print(next)
        ####
        n1,n2 = len(a),len(b)
        k = (n2 + n1 - 1) // n1
        s = (k + 1) * a
        def kmp(s,p):
            c = 0
            m = len(p)
            for i,v in enumerate(s):
                while c and v != p[c]:
                    c = next[c - 1]
                if v == p[c]:
                    c += 1
                if c == m:
                    return k if i < k * n1 else k + 1
                if i - n2 - 1 >= n1: # 此时起始匹配位置已经来到第二份a 后续不可能匹配的到
                    return -1
            return -1
        return kmp(s,b)


459重复的子字符串
给定一个非空的字符串 s ，检查是否可以通过由它的一个子串重复多次构成。
输入: s = "abab"输出: true
解释: 可由子串 "ab" 重复两次构成。
输入: s = "aba"输出: false
输入: s = "abcabcabcabc"输出: true
解释: 可由子串 "abc" 重复四次构成。 (或子串 "abcabc" 重复两次构成。)
class Solution:#暴力方法一：枚举O(n2)----O(1)
    def repeatedSubstringPattern(self, s: str) -> bool:
        n = len(s)
        for i in range(1, n // 2 + 1):
            if n % i == 0:
                if all(s[j] == s[j-i] for j in range(i, n)):
                    return True
        return False
class Solution:#移动匹配
    def repeatedSubstringPattern(self, s: str) -> bool:
        return (s + s).find(s, 1) != len(s)
####
在一个字符串中查询另一个字符串是否出现，可以直接套用 KMP 算法。
设查询串的的长度为 nnn，模式串的长度为 mmm，我们需要判断模式串是否为查询串的子串。那么使用 KMP 算法处理该问题时的时间复杂度是多少？在分析时间复杂度时使用了哪一种分析方法？

如果有多个查询串，平均长度为 nnn，数量为 kkk，那么总时间复杂度是多少？

在 KMP 算法中，对于模式串，我们需要预处理出一个 fail\textit{fail}fail 数组（有时也称为 next\textit{next}next 数组、π\piπ 数组等）。这个数组到底表示了什么？
时间复杂度：O(n)。
空间复杂度：O(n)。
----设查询串的的长度为 nnn，模式串的长度为 mmm，我们需要判断模式串是否为查询串的子串。那么使用 KMP 算法处理该问题时的时间复杂度是多少？在分析时间复杂度时使用了哪一种分析方法？
时间复杂度为 O(n+m)O(n+m)O(n+m)，用到了均摊分析（摊还分析）的方法。
具体地，无论在预处理过程还是查询过程中，虽然匹配失败时，指针会不断地根据 fail\textit{fail}fail 数组向左回退，看似时间复杂度会很高。但考虑匹配成功时，指针会向右移动一个位置，这一部分对应的时间复杂度为 O(n+m)O(n+m)O(n+m)。又因为向左移动的次数不会超过向右移动的次数，因此总时间复杂度仍然为 O(n+m)O(n+m)O(n+m)。
----如果有多个查询串，平均长度为 nnn，数量为 kkk，那么总时间复杂度是多少？
时间复杂度为 O(nk+m)O(nk+m)O(nk+m)。模式串只需要预处理一次。
在 KMP 算法中，对于模式串，我们需要预处理出一个 fail\textit{fail}fail 数组（有时也称为 next\textit{next}next 数组、π\piπ 数组等）。这个数组到底表示了什么？
fail[i]\textit{fail}[i]fail[i] 等于满足下述要求的 xxx 的最大值：s[0:i]s[0:i]s[0:i] 具有长度为 x+1x+1x+1 的完全相同的前缀和后缀。这也是 KMP 算法最重要的一部分。
class Solution:#1==前缀表统（减一）O(n)----O(n)##===================================##===================================##===================================##===================================
    def repeatedSubstringPattern(self, s: str) -> bool:
        if len(s) == 0:
            return False
        nxt = [0] * len(s)
        self.getNext(nxt, s)##next 数组记录的就是最长相同前后缀##===================================##===================================
        print(nxt)##[-1, -1, 0, 1]  ##[-1, -1, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8]
        if nxt[-1] != -1    and len(s)  %(len(s)  -(nxt[-1]+1)) == 0:
            return True
        return False
    def getNext(self, nxt, s):##[0, 0, 0, 0] #"abab"##===================================##===================================
        nxt[0] = -1
        j = -1
        for i in range(1, len(s)):#i--====1--2--3
            while j >= 0 and s[i] != s[j+1]:
                j = nxt[j]
            if s[i] == s[j+1]:
                j += 1             #j==-1  -1  0  1
            nxt[i] = j
        return nxt             #nxt==[-1, -1, 0, 1]
# haystack = "abab"
haystack = "abcabcabcabc"
print(Solution().repeatedSubstringPattern(haystack))#True
                # class Solution:#2==前缀表（不减一）
                #     def repeatedSubstringPattern(self, s: str) -> bool:#"abab"
                #         if len(s) == 0:
                #             return False
                #         nxt = [0] * len(s)#[0, 0, 0, 0]
                #         self.getNext(nxt, s)#"abab"##===================================
                #         print(nxt)#[0, 0, 1, 2]##===================================
                #         if nxt[-1] != 0    and len(s)  %(len(s)  -nxt[-1]) == 0:
                #             return True
                #         return False
                #     def getNext(self, nxt, s):##[0, 0, 0, 0] #"abab"
                #         nxt[0] = 0
                #         j = 0
                #         for i in range(1, len(s)):#i--====1--2--3
                #             while j > 0 and s[i] != s[j]:
                #                 j = nxt[j-1]
                #             if s[i] == s[j]:
                #                 j += 1             #j==0  0  1  2
                #             nxt[i] = j
                #         return nxt             #nxt==[0, 0, 1, 2]
由于单词长度的上限非常小，这个题目可以暴力破解，“遇到困难睡大觉”之类的言论还是不要发了。但如果你在面试里这么做，等着你的就是“回家等通知”+“人才库”了。LC平台上“字典树”的题目比较少，建议还是且做且珍惜，尽量把方法二掌握了吧~
附目前发现的所有官标Hard实际难度为Easy的题目：154，273，745，829，987，1095，1220，1601，2151，2296（最后一个视语言而定）。









