from typing import List
import collections.deque

##380. O(1) 时间插入、删除和获取随机元素##===================================##===================================
# 实现RandomizedSet 类：
# RandomizedSet() 初始化 RandomizedSet 对象
# bool insert(int val) 当元素 val 不存在时，向集合中插入该项，并返回 true ；否则，返回 false 。
# bool remove(int val) 当元素 val 存在时，从集合中移除该项，并返回 true ；否则，返回 false 。
class RandomizedSet:####----方法一：变长数组 + 哈希表----
    def __init__(self):
        self.nums = []
        self.indices = {}
    def insert(self, val: int) -> bool:
        if val in self.indices:
            return False
        self.indices[val] = len(self.nums)
        self.nums.append(val)
        return True

    def remove(self, val: int) -> bool:
        if val not in self.indices:
            return False
        id = self.indices[val]
        self.nums[id] = self.nums[-1]
        self.indices[self.nums[id]] = id
        self.nums.pop()
        del self.indices[val]
        return True

    def getRandom(self) -> int:
        return choice(self.nums)
# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()


                def __xxxx__():
                    pass
                # 单链表----
                class Node:
                    def __init__(self, val):
                        self.val = val
                        self.next = None
                class MyLinkedList:
                    def __init__(self):
                        self._head = Node(0)#虚拟头部节点##===================================##===================================
                        self._count = 0  # 添加的节点数

                    def get(self, index: int) -> int:
                        if 0 <= index < self._count:
                            node = self._head
                            for _ in range(index + 1):
                                node = node.next
                            return node.val
                        else:
                            return -1

                    def addAtHead(self, val: int) -> None:
                        self.addAtIndex(0, val)
                    def addAtTail(self, val: int) -> None:
                        self.addAtIndex(self._count, val)
                    def addAtIndex(self, index: int, val: int) -> None:
                        if index < 0:
                            index = 0
                        elif index > self._count:
                            return
                        # 计数累加
                        self._count += 1
                        add_node = Node(val)
                        prev_node, current_node = None, self._head
                        for _ in range(index + 1):
                            prev_node, current_node = current_node, current_node.next
                        else:
                            prev_node.next, add_node.next = add_node, current_node

                    def deleteAtIndex(self, index: int) -> None:
                        if 0 <= index < self._count:
                            # 计数-1
                            self._count -= 1
                            prev_node, current_node = None, self._head
                            for _ in range(index + 1):
                                prev_node, current_node = current_node, current_node.next
                            else:
                                prev_node.next, current_node.next = current_node.next, None
                class ListNode:
                    def __init__(self, val=0, next=None):
                        self.val = val
                        self.next = next




#链表的复制##===================================##===================================##===================================##===================================
class Solution:
    def copyRandomList(self, head: 'Node') -> 'Node':
        cur = head
        dum = pre = Node(0)
        while cur:
            node = Node(cur.val) # 复制节点 cur
            pre.next = node      # 新链表的 前驱节点 -> 当前节点
            # pre.random = '???' # 新链表的 「 前驱节点 -> 当前节点 」 无法确定
            cur = cur.next       # 遍历下一节点
            pre = node           # 保存当前新节点
        return dum.next
#138. 复制带随机指针的链表
#
# 剑指 Offer 35. 复杂链表的复制
# 请实现 copyRandomList 函数，复制一个复杂链表。
# 在复杂链表中，每个节点除了有一个 next 指针指向下一个节点，
# 还有一个 random 指针指向链表中的任意节点或者 null。
# 输入：head = [[7,null],[13,0],[11,4],[10,2],[1,0]]
# 输出：[[7,null],[13,0],[11,4],[10,2],[1,0]]
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
class Solution:#方法二：拼接+拆分o(n)----o(1)
    def copyRandomList(self, head: 'Node') -> 'Node':
        if not head:
            return
        cur = head
        #1.复制各节点，并构建拼接链表
        while cur:
            tmp = Node(cur.val)
            tmp.next = cur.next
            #
            cur.next = tmp
            cur = tmp.next
        #2.构建各新节点的random指向
        cur = head
        while cur:
            if cur.random:
                cur.next.random = cur.random.next
            cur = cur.next.next
        #
        #3.拆分两链表
        cur = res = head.next
        pre = head
        while cur.next:
            pre.next = pre.next.next
            cur.next = cur.next.next
            pre = pre.next
            cur = cur.next
        pre.next = None#单独处理原链表尾节点
        return res#返回新链表头节点
#
class Solution:#方法一：哈希表----o(n)----o(n)
    def copyRandomList(self, head: 'Node') -> 'Node':
        if not head:
             return
        dic = {}
        # 3.复制各节点，并建立 “原节点 -> 新节点” 的 Map 映射
        cur = head
        while cur:
            dic[cur] = Node(cur.val)
            cur = cur.next
        #
        # 4.构建新节点的next和random指向
        cur = head
        while cur:
            dic[cur].next = dic.get(cur.next)
            dic[cur].random = dic.get(cur.random)
            cur = cur.next
        # 5.返回新链表的头节点
        return dic[head]


















def ____xxxx____():
    pass







##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
#
##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
def ____删____():
    pass
# 237. 删除链表中的节点----中----
# 输入：head = [4,5,1,9], node = 5
# 输出：[4,1,9]
# 解释5的第二个节点，链表变为4->1->9
class Solution:
    def deleteNode(self, node):
        node.val = node.next.val
        node.next = node.next.next

# 203. 移除链表元素
# #给你一个链表的头节点 head 和一个整数 val ，
# # 删除链表中所有满足Node.val == val的节点，并返回新的头节点。
# 输入：head = [1,2,6,3,4,5,6], val = 6输出：[1,2,3,4,5]
# 输入：head = [], val = 1输出：[]
# 输入：head = [7,7,7,7], val = 7输出：[]
class Solution:
    def removeElements(self, head: ListNode, val: int) -> ListNode:
        dummy_head = ListNode(next=head) #添加一个虚拟节点##===================================##===================================
        cur = dummy_head
        while(cur.next!=None):
            if(cur.next.val == val):
                cur.next = cur.next.next #删除cur.next节点
            else:
                cur = cur.next
        return dummy_head.next
#83. 删除排序链表中的重复元素
# head， 删除所有重复的元素，使每个元素只出现一次
# 输入：head = [1,1,2]输出：[1,2]
# 输入：head = [1,1,2,3,3]输出：[1,2,3]
class Solution:#----O(n)----O(1)
    def deleteDuplicates(self, head: ListNode) -> ListNode:
        if not head:
            return head
        cur = head
        while cur.next:
            if cur.val == cur.next.val:
                cur.next = cur.next.next
            else:
                cur = cur.next
        return head
#82. 删除排序链表中的重复元素 II
# head， 删除原始链表中所有重复数字的节点，只留下不同的数字
# 输入：head = [1,2,3,3,4,4,5]输出：[1,2,5]
# 输入：head = [1,1,1,2,3]输出：[2,3]
class Solution:
    def deleteDuplicates(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return head
        dummy = ListNode(0, head)
        cur = dummy
        while cur.next and cur.next.next:
            if cur.next.val == cur.next.next.val:
                x = cur.next.val
                while cur.next and cur.next.val == x:
                    cur.next = cur.next.next
            else:
                cur = cur.next
        return dummy.next
# 面试题 02.01. 移除重复节点
# 移除未排序链表的重复节点。保留最开始的节点
# 输入：[1, 2, 3, 3, 2, 1]输出：[1, 2, 3]
class Solution:#方法一：哈希表----O(n)----O(1)
    def removeDuplicateNodes(self, head: ListNode) -> ListNode:
        if not head:
            return head
        occurred = {head.val}####set
        pos = head
        while pos.next:
            cur = pos.next
            if cur.val not in occurred:
                occurred.add(cur.val)
                pos = pos.next
            else:#当前待删除节点
                pos.next = pos.next.next
        return head
#
#
# class Solution:#方法一：顺序查找n-1
#     def getKthFromEnd(self, head: ListNode, k: int) -> ListNode:
#         node, n = head, 0
#         while node:
#             node = node.next
#             n += 1
#         #
#         node = head
#         for _ in range(n-k):
#             node = node.next
#         return node
# 19. 删除链表的倒数第 N 个结点----快慢双指针
# 给定一个链表，删除链表的倒数第 n 个节点，并且返回链表的头结点。
# 思路：
# 两个指针一前一后，一次遍历。
class Solution:
    def removeNthFromEnd(self, head: ListNode, n: int) -> ListNode:
        # head_dummy = ListNode()
        # head_dummy.next = head
        dummy_head = ListNode(next=head) #添加一个虚拟节点##===================================##===================================
        head_dummy = dummy_head
        #
        #
        slow, fast = head_dummy, head_dummy
        while(n!=0):#fast先往前走n步
            fast = fast.next
            n -= 1
        # for i in range(n):
        #     fast = fast.next
        while(fast.next!=None):#fast.next
            slow = slow.next
            fast = fast.next
        #fast 走到结尾后，slow的下一个节点为倒数第N个节点
        slow.next = slow.next.next #删除
        return head_dummy.next##===================================





##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
#
##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
def ____改____24两两交换链表中的节点__重排链表__分隔链表__():
    pass
#24. 两两交换链表中的节点====改
class Solution:
    def swapPairs(self, head: ListNode) -> ListNode:
        res = ListNode(next=head)  # 添加一个虚拟节点##===================================##===================================
        pre = res
        # 必须有pre的下一个和下下个才能交换，否则说明已经交换结束了
        while pre.next and pre.next.next:
            cur = pre.next
            post = pre.next.next

            # pre，cur，post对应最左，中间的，最右边的节点
            cur.next = post.next
            post.next = cur
            #
            #
            pre.next = post  ##===================================##===================================
            pre = pre.next.next
        return res.next


#86. 分隔链表##===================================##===================================##===================================##===================================
# head和一个特定值x，请你对链表进行分隔，
# 使得所有小于x 的节点都出现在大于或等于x的节点之前
# 你应当保留两个分区中每个节点的初始相对位置。
# 输入head=[1,4,3,2,5,2], x=3输出[1,2,2,4,3,5]
# 输入head=[2,1], x=2输出[1,2]
class Solution:
    def partition(self,head:Optional[ListNode], x: int) -> Optional[ListNode]:
        dummy = ListNode()
        dummy.next, pre, cur = head, dummy, head
        helper = []
        if not head:
            return None
        while cur.next:
            if cur.val < x:
                cur = cur.next
                pre = pre.next
            else:
                pre.next = cur.next
                cur.next = None
                helper.append(cur)
                cur = pre.next
        if cur.val >= x:
            helper.append(cur)
            cur = pre
        #
        while helper:
            cur.next = helper.pop(0)
            cur = cur.next
        return dummy.next


#143. 重排链表##===================================##===================================##===================================##===================================
# 给定一个单链表L的头节点head ，单链表L表示为：
# L0 → L1 → … → Ln - 1 → Ln
# 请将其重新排列后变为：
# L0 → Ln → L1 → Ln - 1 → L2 → Ln - 2 → …
# 不能只是单纯的改变节点的值，而是实际的节点交换
# 输入：head = [1,2,3,4]输出：[1,4,2,3]
# 输入：head = [1,2,3,4,5]输出：[1,5,2,4,3]
class Solution:#----O(N)----O(N)
    def reorderList(self, head: Optional[ListNode]) -> None:
        if not head:
            return
        vec = []
        node = head
        while node:
            vec.append(node)
            node = node.next
        #
        i, j = 0, len(vec)-1#双指针##===================================
        while i < j:
            vec[i].next = vec[j]
            i += 1
            if i == j:
                break
            vec[j].next = vec[i]
            j -= 1
        vec[i].next = None
# 方法二：寻找链表中点 + 链表逆序 + 合并链表
# 原链表的左半端和反转后的右半端合并后的结果。
# 三步：
# 1--找到原链表的中点（参考「876. 链表的中间结点」）
# 我们可以使用快慢指针来O(N)地找到链表的中间节点。
# 2--将原链表的右半端反转（参考「206. 反转链表」）
# 我们可以使用迭代法实现链表的反转。
# 3--将原链表的两端合并。
# 因为两链表长度相差不超过 11，因此直接合并即可。
class Solution:
    def reorderList(self, head: ListNode) -> None:
        if not head:
            return
        mid = self.middleNode(head)
        l1 = head
        l2 = mid.next
        mid.next = None
        l2 = self.reverseList(l2)
        self.mergeList(l1, l2)
    ####876. 链表的中间结点」
    def middleNode(self, head: ListNode) -> ListNode:
        slow = fast = head
        # while fast.next and fast.next.next:
        while fast and fast.next:#双指针##===================================
            slow = slow.next
            fast = fast.next.next
        return slow
    ####206. 反转链表」
    def reverseList(self, head: ListNode) -> ListNode:
        prev = None
        curr = head#双指针##===================================
        while curr:
            nextTemp = curr.next
            curr.next = prev
            prev = curr
            curr = nextTemp
        return prev
    ####合并两个链表--两链表长度相差不超过1，直接合并即可。
    def mergeList(self, l1: ListNode, l2: ListNode):
        while l1 and l2:
            l1_tmp = l1.next
            l2_tmp = l2.next

            l1.next = l2
            l1 = l1_tmp

            l2.next = l1
            l2 = l2_tmp


##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
#
##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
def ____查____():
    pass
#876. 链表的中间结点
# 给定一个头结点为 head 的非空单链表，返回链表的中间结点。
# 如果有两个中间结点，则返回第二个中间结点。
# 输入：[1,2,3,4,5]
# 输出：此列表中的结点 3 (序列化形式：[3,4,5])
# 注意，我们返回了一个 ListNode 类型的对象 ans，这样：
# 输入：[1,2,3,4,5,6]
# 输出：此列表中的结点 4 (序列化形式：[4,5,6])
# 由于该列表有两个中间，值分别为3和4，我们返回第二个结点
class Solution:
    def middleNode(self, head: ListNode) -> ListNode:
        slow = fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow

# 剑指 Offer 22. 链表中倒数第k个节点
#给定一个链表: 1->2->3->4->5,和k=2,,,,返回链表4->5.
class Solution:#双指针n-1
    def getKthFromEnd(self, head: ListNode, k: int) -> ListNode:
        dummy_head = ListNode(next=head)#添加一个虚拟节点
        head_dummy = dummy_head
        #
        #
        slow, fast = head_dummy, head_dummy
        #fast, slow = head, head####也可以##===================================
        while k > 0:
            fast=fast.next
            k = k-1
        while fast:
            fast= fast.next
            slow = slow.next
        return slow


####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
#
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
def ____反转____反转区间__K个一组翻转链表():
    pass
                # # 剑指 Offer II 027. 回文链表##===================================
                # #
                # #234.回文链表----题相同：https://leetcode-cn.com/problems/palindrome-linked-list/
                # # 给定一个链表的 头节点 head ，请判断其是否为回文链表。
                # # 如果一个链表是回文，那么链表节点序列从前往后看和从后往前看是相同的。
                # class Solution:
                #     def isPalindrome(self, head: ListNode) -> bool:
                #         vals = []
                #         current_node = head
                #         while current_node is not None:
                #             vals.append(current_node.val)
                #             current_node = current_node.next
                #         return vals == vals[::-1]
        #234. 回文链表
        # 单链表的头节点head，判断是否为回文
        class Solution:
            def isPalindrome(self, head: Optional[ListNode]) -> bool:
                 l = []
                 while head:
                     l.append(head.val)
                     head = head.next
                 return l==l[::-1]
        ####打印链表
        class Solution:
            def isPalindrome(self, head: Optional[ListNode]) -> bool:
                 l = []
                 while head:
                     l.append(head.val)
                     head = head.next
                 return l#l[::-1]
#206. 反转链表----双指针
class Solution:
    def reverseList(self, head: ListNode) -> ListNode:
        pre = None
        cur = head##===================================
        #
        while(cur!=None):
            temp = cur.next #保存一下 cur的下一个节点，因为接下来要改变cur->next
            cur.next = pre #反转
            #
            pre = cur
            cur = temp
        return pre
# head = [1, 2, 3, 4, 5]
# print(Solution().reverseList(head))
class Solution:
     def reverseList(self, head: ListNode) -> ListNode:
         left, right = None, head #用right是便于理解
         while right:
             tmp = right.next
             right.next = left
             #
             left = right
             right = tmp
         return left
class Solution:
     def reverseList(self, head: ListNode) -> ListNode:
         left, right = None, head
         while right:
             left, right, left.next = right, right.next, left
         return left
#92. 反转链表 II----反转区间----
# 给你单链表的头指针head和两个整数left和right，其中 left <= right
# 请你反转从位置 left 到位置 right 的链表节点，返回 反转后的链表
# 输入：head = [1,2,3,4,5], left = 2, right = 4输出：[1,4,3,2,5]
# 输入：head = [5], left = 1, right = 1输出：[5]
class Solution:#----O(N)----O(1)
    def reverseBetween(self, head: ListNode, left: int, right: int) -> ListNode:
        # 设置 dummyNode 是这一类问题的一般做法
        dummy_node = ListNode(-1)
        dummy_node.next = head
        pre = dummy_node
        for _ in range(left - 1):
            pre = pre.next
        #
        cur = pre.next
        for _ in range(right - left):
            next = cur.next
            cur.next = next.next
            next.next = pre.next
            pre.next = next
        return dummy_node.next


# 25. K 个一组翻转链表##===================================##===================================##===================================##===================================
#给你链表的头节点head，每k个节点一组进行翻转，请你返回修改后的链表。
# k是一个正整数，它的值小于或等于链表的长度。
# 不能只单纯的改变节点的值，而是需要实际进行节点交换
# 输入：head = [1,2,3,4,5], k = 2
# 输出：[2,1,4,3,5]
class Solution:
    #206. 翻转一个子链表，并且返回新的头与尾
    def reverse(self, head: ListNode, tail: ListNode):
        prev = tail.next
        p = head#双指针##===================================
        while prev != tail:
            nex = p.next
            p.next = prev
            prev = p
            p = nex
        return tail, head
    def reverseKGroup(self, head: ListNode, k: int) -> ListNode:
        hair = ListNode(0)
        hair.next = head
        pre = hair
        while head:
            tail = pre
            # 查看剩余部分长度是否大于等于 k
            for i in range(k):
                tail = tail.next
                if not tail:
                    return hair.next
            nex = tail.next
            head, tail = self.reverse(head, tail)
            # 把子链表重新接回原链表
            pre.next = head
            tail.next = nex
            pre = tail
            head = tail.next
        return hair.next




##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
##===================================##===================================##===================================##===================================
def 相交__环形xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
# 61. 旋转链表====改
#头节点head，旋转链表，将链表每个节点向右移动k个位置
# 输入：head = [1,2,3,4,5], k = 2输出：[4,5,1,2,3]
class Solution:
    def rotateRight(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        if k == 0 or not head or not head.next:
            return head
        n = 1
        cur = head
        while cur.next:
            cur = cur.next
            n += 1
        #
        if (add := n-k%n) == n:
            return head
        #
        cur.next = head
        while add:
            cur = cur.next
            add -= 1
        ret = cur.next
        cur.next = None
        return ret




# 160. 相交链表
# 单链表的头节点headA和headB，返回两个单链表相交的起始节点
# 如果两个链表不存在相交节点，返回 null 。
class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> ListNode:
        def get_len(head): # 计算链表长度(节点数)
            length = 0
            while head:
                length+=1
                head = head.next
            return length
        lenA = get_len(headA)
        lenB = get_len(headB)
        if lenA>lenB: # 统一为A长度小于等于B
            headA, headB = headB, headA
            lenA, lenB = lenB, lenA
        for i in range(lenB - lenA):
            headB=headB.next#长的链表先走几步使两链表等长
        while headA:#然后开始遍历
            if headA==headB:
                return headA
            headA = headA.next
            headB = headB.next
        return
#面试题 02.07. 链表相交----快慢双指针========答案有些垃圾，需要重新查找，##===================================##===================================##===================================##===================================
class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> ListNode:
        """
        根据快慢法则，走的快的一定会追上走得慢的。
        在这道题里，有的链表短，他走完了就去走另一条链表，我们可以理解为走的快的指针。
        那么，只要其中一个链表走完了，就去走另一条链表的路。如果有交点，他们最终一定会在同一个
        位置相遇
        """
        cur_a, cur_b = headA, headB     # 用两个指针代替a和b
        while cur_a != cur_b:
            cur_a = cur_a.next if cur_a else headB      # 如果a走完了，那么就切换到b走
            cur_b = cur_b.next if cur_b else headA      # 同理，b走完了就切换到a
        return cur_a

# 141. 环形链表
# 给你一个链表的头节点 head ，判断链表中是否有环
class Solution:
    def hasCycle(self, head: ListNode) -> bool:
        if not head or not head.next:
            return False
        slow = head
        fast = head.next##===================================
        while fast and fast.next:
            if slow == fast:
                return True
            slow = slow.next
            fast = fast.next.next
        return False
#142. 环形链表 II----快慢双指针##===================================##===================================
# 给定一个链表的头节点  head ，返回链表开始入环的第一个节点。 如果链表无环，则返回 null。
# 输入：head = [3,2,0,-4], pos = 1输出：返回索引为 1 的链表节点
# 解释：链表中有一个环，其尾部连接到第二个节点。
class Solution:
    def detectCycle(self, head: ListNode) -> ListNode:
        slow, fast = head, head##===================================
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            #
            #
            # 如果相遇
            if slow == fast:
                p = head
                q = slow
                while p!=q:
                    p = p.next
                    q = q.next
                #你也可以return q
                return p
        return None
class Solution:
    def detectCycle(self, head: ListNode) -> ListNode:
        slow, fast = head, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow == fast:
                fast = head
                cnt = 0
                while fast != slow:
                    slow  = slow.next
                    fast = fast.next
                    cnt +=1
                return slow
        return




def 链表求和__21合并两个有序链表__23合并K个升序链表__xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
#面试题 02.05. 链表求和
# 输入：(7 -> 1 -> 6) + (5 -> 9 -> 2)，即617 + 295==912
# 输出：2 -> 1 -> 9，即912
class Solution(object):
    def addTwoNumbers(self, l1, l2):
        l1_v, l2_v = [], []
        while l1:##===================================
            l1_v.append(str(l1.val))
            l1 = l1.next
        while l2:##===================================
            l2_v.append(str(l2.val))
            l2 = l2.next
        l1_v = list(reversed(l1_v))
        l2_v = list(reversed(l2_v))
        l1_v = int(''.join(l1_v))
        l2_v = int(''.join(l2_v))
        l = str(l1_v + l2_v)
        #
        p = None
        for val in l:
            cur = ListNode(int(val))
            cur.next = p
            p = cur
        return p
# class Solution:
#     def addTwoNumbers(self, l1: ListNode, l2: ListNode) -> ListNode:
#         s1, s2 = [], []
#         while l1:
#             s1.append(l1.val)
#             l1 = l1.next
#         while l2:
#             s2.append(l2.val)
#             l2 = l2.next
#         ans = None
#         carry = 0
#         while s1 or s2 or carry != 0:
#             a = 0 if not s1 else s1.pop()
#             b = 0 if not s2 else s2.pop()
#             cur = a + b + carry
#             carry = cur // 10
#             cur %= 10
#             curnode = ListNode(cur)
#             curnode.next = ans
#             ans = curnode
#         return ans
#面试题 02.05. 链表求和
#
#2. 两数相加
#给你两个非空的链表，表示两个非负的整数。
# 它们每位数字都是按照逆序的方式存储的，并且每个节点只能存储一位数字。
# 请你将两个数相加，并以相同形式返回一个表示和的链表。
# 你可以假设除了数字 0 之外，这两个数都不会以 0 开头。
# 输入：l1 = [2,4,3], l2 = [5,6,4]输出：[7,0,8]解释：342 + 465 = 807.
# 输入：l1 = [0], l2 = [0]输出：[0]
# 输入：l1 = [9,9,9,9,9,9,9], l2 = [9,9,9,9]输出：[8,9,9,9,0,0,0,1]
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        s1, s2 = [], []
        while l1:
            s1.append(l1.val)
            l1 = l1.next
        while l2:
            s2.append(l2.val)
            l2 = l2.next
        s1 = s1[::-1]##===================================
        s2 = s2[::-1]##===================================
        ans = None
        carry = 0
        head = current = ListNode(0)#后插法807变为708##===================================
        while s1 or s2 or carry != 0:
            a = 0 if not s1 else s1.pop()
            b = 0 if not s2 else s2.pop()
            cur = a + b + carry
            carry = cur // 10
            cur %= 10
            current.next = ListNode(cur)#后插法807变为708##===================================
            current = current.next
        return head.next
        #
        #
            # curnode = ListNode(cur)#前插法807变为807##===================================
            # curnode.next = ans
            # ans = curnode
        # return ans
        #
        #
        class Solution:
            def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
                head = cur = ListNode(0)
                carry = 0
                while l1 or l2:
                    if l1 and l2:
                        sumv = carry + l1.val + l2.val
                        carry = sumv//10
                        cur.next = ListNode(sumv%10)
                        cur = cur.next
                        l1, l2 = l1.next, l2.next
                    elif not l1 and not l2:
                        if carry > 0:
                            cur.next = ListNode(carry)
                        else:
                            cur.next = None
                    else:
                        if not l1:
                            l1, l2 = l2, l1
                        if carry == 0:
                            cur.next = l1
                            break
                        else:
                            sumv = carry + l1.val
                            carry = sumv//10
                            cur.next = ListNode(sumv%10)
                            cur = cur.next
                            l1 = l1.next
                if carry == 1:
                    cur.next = ListNode(1)
                return head.next
#445. 两数相加 II#----链表----
# 给你两个非空链表来代表两个非负整数。数字最高位位于链表开始位置。
# 它们的每个节点只存储一位数字。将这两数相加会返回一个新的链表。
# 你可以假设除了数字 0 之外，这两个数字都不会以零开头。
# 输入：l1 = [7,2,4,3], l2 = [5,6,4]输出：[7,8,0,7]
# 输入：l1 = [2,4,3], l2 = [5,6,4]输出：[8,0,7]
# 输入：l1 = [0], l2 = [0]输出：[0]
class Solution:#栈栈栈栈----O(max(m,n))----O(m+n)----
    def addTwoNumbers(self, l1: ListNode, l2: ListNode) -> ListNode:
        s1, s2 = [], []
        while l1:
            s1.append(l1.val)
            l1 = l1.next
        while l2:
            s2.append(l2.val)
            l2 = l2.next
        ans = None
        carry = 0
        while s1 or s2 or carry != 0:
            a = 0 if not s1 else s1.pop()
            b = 0 if not s2 else s2.pop()
            cur = a + b + carry
            carry = cur // 10
            cur %= 10
            curnode = ListNode(cur)#前插法807变为807##===================================
            curnode.next = ans
            ans = curnode
        return ans






# 21. 合并两个有序链表
#
# 剑指 Offer 25. 合并两个排序的链表
# 输入：1->2->4, 1->3->4
# 输出：1->1->2->3->4->4
class Solution:#----迭代
    def mergeTwoLists(self, l1: ListNode, l2: ListNode) -> ListNode:
        prehead = ListNode(-1)#或者None
        prev = prehead
        while l1 and l2:
            if l1.val <= l2.val:
                prev.next = l1
                l1 = l1.next
            else:
                prev.next = l2
                l2 = l2.next##===================================
            prev = prev.next##===================================
        # 合并后 l1 和 l2 最多只有一个还未被合并完，我们直接将链表末尾指向未合并完的链表即可
        prev.next = l1 if l1 is not None    else l2
        return prehead.next##===================================
        class Solution:
            def mergeTwoLists(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
                 if not l1:
                      return l2
                 if not l2:
                     return l1
                 if l2.val < l1.val:
                     l1, l2 = l2,l1
                 dummy = cur = ListNode()
                 dummy = l1
                 while l1 and l2:
                     if l2.val < l1.val:
                         l1, l2 = l2,l1
                     cur.next = l1
                     cur = cur.next
                     l1 = l1.next
                 if not l1: cur.next = l2
                 elif not l2: cur.next = l1
                 return dummy
# class Solution:#----递归
#     def mergeTwoLists(self, l1: ListNode, l2: ListNode) -> ListNode:
#         if l1 is None:
#             return l2
#         elif l2 is None:
#             return l1
#         elif l1.val < l2.val:
#             l1.next = self.mergeTwoLists(l1.next, l2)
#             return l1
#         else:
#             l2.next = self.mergeTwoLists(l1, l2.next)
#             return l2






# 23. 合并K个升序链表====剑指 Offer II 078. 合并排序链表
# 输入：lists = [[1,4,5],[1,3,4],[2,6]]
# 输出：[1,1,2,3,4,4,5,6]
class Solution:#----
    def mergeKLists(self, lists: List[ListNode]) -> ListNode:
        if not lists:return
        n = len(lists)
        return self.merge(lists, 0, n-1)
    def merge(self,lists, left, right):
        if left == right:
            return lists[left]
        mid = left + (right - left) // 2
        l1 = self.merge(lists, left, mid)
        l2 = self.merge(lists, mid+1, right)
        return self.mergeTwoLists(l1, l2)
    def mergeTwoLists(self,l1, l2):
        if not l1:
            return l2
        if not l2:
            return l1
        if l1.val < l2.val:
            l1.next = self.mergeTwoLists(l1.next, l2)
            return l1
        else:
            l2.next = self.mergeTwoLists(l1, l2.next)
            return l2
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if not lists:
            return
        return self.mer_nums(lists)
    def mer_nums(self,nums):
        if not nums:
            return
        if len(nums)==1:return nums[0]
        mid=len(nums)//2
        l1=self.mer_nums(nums[:mid])
        l2=self.mer_nums(nums[mid:])
        root=ListNode(-1)
        cur=root
        while l1 and l2:
            if l1.val<l2.val:
                cur.next=l1
                l1=l1.next
            else:
                cur.next=l2
                l2=l2.next
            cur=cur.next
        if l1:
            cur.next=l1
        if l2:
            cur.next=l2
        return root.next
        # 23. 合并K个升序链表====剑指 Offer II 078. 合并排序链表
        # 思路：
        # 分治法，K个链表，N个节点，则时间复杂度为NlogK。
        # 因为分治是两两合并，如16个链表，第一次合并为8个，
        # 第二次合并为4个，第三次2个，第四次合并结束，因此合并logK轮
        # 每轮合并时，每次比较都能得到抽出一个节点，因此每轮均为N。
        # 如果是一次合并，即第一次1和2合并，之后12和3合并，
        # 之后123和4合并的话，复杂度则为N^2.
        # 输入：lists = [[1,4,5],[1,3,4],[2,6]]
        # 输出：[1,1,2,3,4,4,5,6]
        class Solution:#递归##===================================
            def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
                if not lists:
                    return
                self.lists = lists
                return self.splitMerge(0,len(lists)-1)

            def splitMerge(self,left,right):
                # 不断二分，直到每次不能再分
                if left==right:
                    return self.lists[left]
                mid = left + (right-left)//2
                left_ll = self.splitMerge(left,mid)
                right_ll = self.splitMerge(mid+1,right)
                return self.merge2Lists(left_ll, right_ll)

            def merge2Lists(self, left_ll, right_ll):
                if not left_ll: return right_ll
                if not right_ll: return left_ll
                if left_ll.val > right_ll.val:
                    left_ll, right_ll = right_ll, left_ll
                left_ll.next = self.merge2Lists(left_ll.next,right_ll)
                return left_ll




####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
#
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
def 排序____插入排序__归并排序__xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass


# 147. 对链表进行插入排序----插入排序
# 给定单个链表的头 head ，使用 插入排序 对链表进行排序，并返回 排序后链表的头 。
# 插入排序是迭代的，每次只移动一个元素，直到所有元素可以形成一个有序的输出列表。
# 每次迭代中，插入排序只从输入数据中移除一个待排序的元素，找到它在序列中适当的位置，并将其插入。
# 重复直到所有输入数据插入完为止。
#时间复杂度：O(n^2)其中n是链表的长度。空间复杂度：O(1)
class Solution:
    def insertionSortList(self, head: ListNode) -> ListNode:
        if not head:
            return head
        dummyHead = ListNode(0)
        dummyHead.next = head
        #
        lastSorted = head
        curr = head.next
        while curr:
            if lastSorted.val <= curr.val:
                lastSorted = lastSorted.next
            else:
                prev = dummyHead
                while prev.next.val <= curr.val:
                    prev = prev.next
                lastSorted.next = curr.next
                curr.next = prev.next
                prev.next = curr
            curr = lastSorted.next
        return dummyHead.next




# 148. 排序链表----归并排序
# 给你链表的头结点 head ，请将其按 升序 排列并返回 排序后的链表
# 方法一：自顶向下归并排序----对链表自顶向下归并排序的过程如下。
# 1找到链表的中点，以中点为分界，将链表拆分成两个子链表。寻找链表的中点可以使用快慢指针的做法，
# 快指针每次移动2步，慢指针每次移动1步，当快指针到达链表末尾时，慢指针指向的链表节点即为链表的中点。
# 2对两个子链表分别排序。
# 3将两个排序后的子链表合并。使用21.合并两个有序链表的做法，将两个有序的子链表进行合并。
class Solution:
    def sortList(self, head: ListNode) -> ListNode:
        def sortFunc(head: ListNode, tail: ListNode) -> ListNode:
            if not head:
                return head
            if head.next == tail:
                head.next = None
                return head
            slow = fast = head
            while fast != tail:
                slow = slow.next
                fast = fast.next
                if fast != tail:
                    fast = fast.next
            mid = slow
            return merge(sortFunc(head, mid), sortFunc(mid, tail))
        def merge(head1: ListNode, head2: ListNode) -> ListNode:
            dummyHead = ListNode(0)
            temp, temp1, temp2 = dummyHead, head1, head2
            while temp1 and temp2:
                if temp1.val <= temp2.val:
                    temp.next = temp1
                    temp1 = temp1.next
                else:
                    temp.next = temp2
                    temp2 = temp2.next
                temp = temp.next
            if temp1:
                temp.next = temp1
            elif temp2:
                temp.next = temp2
            return dummyHead.next
        #
        return sortFunc(head, None)
# python+快速排序
#快速排序的最坏时间是o(n^2)，均摊复杂度才是o(nlogn)
class Solution:
    def sortList(self, head: ListNode) -> ListNode:
        if head is None: return head
        # 三个链表，比数小，相等，大的数组成的链表
        big = None
        small = None
        equal = None
        cur = head
        while cur is not None:
            t = cur
            cur = cur.next
            if t.val < head.val:
                t.next = small
                small = t
            elif t.val > head.val:
                t.next = big
                big = t
            else:
                t.next = equal
                equal = t
        # 拆完各自排序即可，equal 无需排序
        big = self.sortList(big)##===================================
        small = self.sortList(small)##===================================
        #
        ret = ListNode(None)##===================================
        cur = ret##===================================
        # 将三个链表组合成一起，这一步复杂度是 o(n)
        # 同时返回链表的头指针和尾指针加速链表的合并
        for p in [small, equal, big]:
            while p is not None:
                cur.next = p
                p = p.next
                cur = cur.next
                cur.next = None
        return ret.next
class Solution:
    def sortList(self, head: ListNode) -> ListNode:
        # 快速排序
        if not head: return None
        # small equal large 的缩写
        # 都指向相应链表的 head
        small = e = large = None
        target = head.val
        while head:
            nxt = head.next
            if head.val > target:
                head.next = large
                large = head
            elif head.val == target:
                head.next = e
                e = head
            else:
                head.next = small
                small = head
            head = nxt
        small = self.sortList(small)
        largel = self.sortList(large)
        #
        # 合并 3 个链表
        dummy = ListNode(0)
        cur = dummy  # cur: 非 None 的尾节点
        # p: 下一个需要连接的节点
        for p in [small, e, large]:
            while p:
                cur.next = p
                p = p.next
                cur = cur.next
        return dummy.next



