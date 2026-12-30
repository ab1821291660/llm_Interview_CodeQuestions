


def ____338比特位计数__461汉明距离________():
    pass
#剑指 Offer 65. 不用加减乘除做加法
# 写一个函数，求两个整数之和，要求在函数体内不得使用 “+”、“-”、“*”、“/” 四则运算符号。
# 输入: a = 1, b = 1输出: 2
class Solution:
    def add(self, a: int, b: int) -> int:
        x = 0xffffffff
        a, b = a & x, b & x
        while b != 0:
            a, b = (a ^ b), (a & b) << 1 & x
        return a if a <= 0x7fffffff else ~(a ^ x)
class Solution:
    def add(self, a: int, b: int) -> int:
        mask = 0xffffffff
        a &= mask
        b &= mask
        while b:
            tmp = a ^ b#无需 & mask，因为 a的高位（32位以上，不包括）都为0， b的高位也都为0
            adv = ((a & b) << 1) & mask#每一个潜在的运算都要模拟自己在int32的空间中， 主要原因是 << 1 会造成潜在越界。
            a = tmp
            b = adv
        return ~(a ^ mask) if a & (1 << 31) else a
class Solution(object):
    def add(self, a, b):#非递归（python）
        # (n & 0xffffffff)进行这种变换的原因是,如果存在负数则需要转换成补码的形式,正数补码是他本身
        a &= 0xffffffff
        b &= 0xffffffff
        while b != 0:
            carry = ((a & b) << 1) & 0xffffffff#如果是负数,转换成补码形式
            a ^= b
            b = carry
        # return a if a < 0x80000000 else ~(a ^ 0xffffffff)
        if a < 0x80000000:#如果是正数的话直接返回
            return a
        else:
            return  ~(a^0xffffffff)#是负数的话,转化成其原码




# 剑指 Offer 15. 二进制中1的个数
#
#338. 比特位计数
# 整数n，对于0 <= i <= n 中的每个i，计算其二进制表示中1的个数，
# 返回一个长度为 n + 1 的数组 ans 作为答案。
# 输入：n = 5输出：[0,1,1,2,1,2]
# 解释：
# 0 --> 0
# 1 --> 1
# 2 --> 10
# 3 --> 11
# 4 --> 100
# 5 --> 101
#方法一：Brian Kernighan 算法
# Brian Kernighan 算法的原理是：对于任意整数 xx，令x=x&(x−1)，
# 该运算将xx 的二进制表示的最后一个1变成0。
# 因此，对x重复该操作，直到x变成 0，则操作次数即为x的「一比特数」
class Solution:
    def countBits(self, n: int) -> List[int]:
        def countOnes(x: int) -> int:
            #https://leetcode.cn/problems/er-jin-zhi-zhong-1de-ge-shu-lcof/solution/er-jin-zhi-zhong-1de-ge-shu-by-leetcode-50bb1/
            # ret = sum(1 for i in range(32) if n & (1 << i))
            ones = 0
            while x > 0:
                x &= (x - 1)
                ones += 1
            return ones
        bits = [countOnes(i) for i in range(n + 1)]
        return bits#时间复杂度：O(nlogn)空间复杂度：O(1)
    # # 方法二：动态规划——最高有效位
    # class Solution:
    #     def countBits(self, n: int) -> List[int]:
    #         bits = [0]
    #         highBit = 0
    #         for i in range(1, n+1):
    #             if i & (i - 1) == 0:
    #                 highBit = i
    #             bits.append(bits[i - highBit] + 1)
    #         return bits#时间复杂度：O(nlogn)空间复杂度：O(1)
# 461汉明距离
# 两个整数之间的指的是这两个数字对应二进制位不同的位置的数目。
# 给你两个整数 x 和 y，计算并返回它们之间的汉明距离。
# 输入：x = 1, y = 4输出：2
# 解释：
# 1   (0 0 0 1)
# 4   (0 1 0 0)
#        ↑   ↑
# 上面的箭头指出了对应二进制位不同的位置。
# 解题1 异或速解：
class Solution:
    def hammingDistance(self, x, y):
        return bin(x ^ y).count('1')
# 解题2 字符串解题：
class Solution:
    def hammingDistance(self, x: int, y: int) -> int:
        ret = 0
        bx, by = bin(x)[2:].zfill(32), bin(y)[2:].zfill(32)
        for i in range(32):
            if bx[i] != by[i]:
                ret += 1
        return ret
#470. 用 Rand7() 实现 Rand10()
# rand7可生成[1,7]范围内的均匀随机整数，试写rand10 生成[1,10] 范围内的均匀随机整数。
# 你只能调用 rand7() 且不能调用其他方法。请不要使用系统的 Math.random() 方法。
# 每个测试用例将有一个内部参数 n，即你实现的函数 rand10() 在测试时将被调用的次数。
# 输入: 1输出: [2]
# 输入: 2输出: [2,8]
class Solution:
    def rand10(self) -> int:
        while True:
            row = rand7()
            col = rand7()
            idx = (row - 1) * 7 + col
            if idx <= 40:
                return 1 + (idx - 1) % 10



# #89. 格雷编码
# n 位格雷码序列 是一个由 2n 个整数组成的序列，其中：
# 每个整数都在范围 [0, 2n - 1] 内（含 0 和 2n - 1）
# 第一个整数是 0
# 一个整数在序列中出现 不超过一次
# 每对 相邻 整数的二进制表示 恰好一位不同 ，且
# 第一个 和 最后一个 整数的二进制表示 恰好一位不同
# 给你一个整数 n ，返回任一有效的 n 位格雷码序列 。
# 示例 1：
# 输入：n = 2
# 输出：[0,1,3,2]
# 解释：
# [0,1,3,2] 的二进制表示是 [00,01,11,10] 。
# - 00 和 01 有一位不同
# - 01 和 11 有一位不同
# - 11 和 10 有一位不同
# - 10 和 00 有一位不同
# [0,2,3,1] 也是一个有效的格雷码序列，其二进制表示是 [00,10,11,01] 。
# - 00 和 10 有一位不同
# - 10 和 11 有一位不同
# - 11 和 01 有一位不同
# - 01 和 00 有一位不同
# 示例 2：
# 输入：n = 1
# 输出：[0,1]
class Solution:
    def grayCode(self, n: int) -> List[int]:
        ans = [0] * (1 << n)
        for i in range(1 << n):
            ans[i] = (i >> 1) ^ i
        return ans

231. 2 的幂
输入：n = 16
输出：true
解释：24 = 16
# 给你一个整数n，请你判断该整数是否是 2 的幂次方。如果是，返回 true ；否则，返回 false 。
# 如果存在一个整数 x 使得 n == 2x ，则认为 n 是 2 的幂次方。
class Solution:##方法一：二进制表示
    def isPowerOfTwo(self, n: int) -> bool:
        return n > 0 and (n & (n - 1)) == 0
class Solution:##方法二：判断是否为最大 222 的幂的约数
    BIG = 2**30
    def isPowerOfTwo(self, n: int) -> bool:
        return n > 0 and Solution.BIG % n == 0

