from typing import List
import collections.deque
import sys


def 二叉树xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx():
    pass
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
# 前序遍历-递归-LC144_二叉树的前序遍历
class Solution:
    def preorderTraversal(self, root: TreeNode) -> List[int]:
        # 保存结果
        result = []
        def traversal(root: TreeNode):
            if root == None:
                return
            result.append(root.val)  # 前序
            traversal(root.left)  # 左
            traversal(root.right)  # 右
        traversal(root)
        return result
# 中序遍历-递归-LC94_二叉树的中序遍历
class Solution:
    def inorderTraversal(self, root: TreeNode) -> List[int]:
        result = []
        def traversal(root: TreeNode):
            if root == None:
                return
            traversal(root.left)  # 左
            result.append(root.val)  # 中序
            traversal(root.right)  # 右
        traversal(root)
        return result
# 中序遍历
 class Solutio:
     def inorderTraversal(self, root: TreeNode) -> List[int]:
         if not root:
             return []
         return self.inorderTraversal(root.left) + [root.val] + self.inorderTraversal(root.right)
# 后序遍历-递归-LC145_二叉树的后序遍历
class Solution:
    def postorderTraversal(self, root: TreeNode) -> List[int]:
        #
        result = []
        def traversal(root: TreeNode):
            if root == None:
                return
            traversal(root.left)  # 左
            traversal(root.right)  # 右
            result.append(root.val)  # 后序
        traversal(root)
        return result
                # # 前序遍历-迭代-LC144_二叉树的前序遍历##===================================#迭代##===================================
                # class Solution:
                #     def preorderTraversal(self, root: TreeNode) -> List[int]:
                #         # 根结点为空则返回空列表
                #         if not root:
                #             return []
                #         stack = [root]
                #         #
                #         result = []
                #         while stack:
                #             node = stack.pop()
                #             # 中结点先处理
                #             result.append(node.val)##===================================
                #             # 右孩子先入栈##===================================
                #             if node.right:
                #                 stack.append(node.right)
                #             # 左孩子后入栈
                #             if node.left:
                #                 stack.append(node.left)
                #         return result
                # # 中序遍历-迭代-LC94_二叉树的中序遍历
                # class Solution:
                #     def inorderTraversal(self, root: TreeNode) -> List[int]:
                #         if not root:
                #             return []
                #         stack = []  # 不能提前将root结点加入stack中
                #         result = []
                #         cur = root
                #         while cur or stack:
                #             # 先迭代访问最底层的左子树结点
                #             if cur:
                #                 stack.append(cur)
                #                 cur = cur.left
                #             # 到达最左结点后处理栈顶结点
                #             else:
                #                 cur = stack.pop()
                #                 result.append(cur.val)
                #                 # 取栈顶元素右结点
                #                 cur = cur.right
                #         return result
                # # 后序遍历-迭代-LC145_二叉树的后序遍历
                # class Solution:
                #     def postorderTraversal(self, root: TreeNode) -> List[int]:
                #         if not root:
                #             return []
                #         stack = [root]
                #         result = []
                #         while stack:
                #             node = stack.pop()
                #             # 中结点先处理
                #             result.append(node.val)
                #             # 左孩子先入栈
                #             if node.left:
                #                 stack.append(node.left)
                #             # 右孩子后入栈
                #             if node.right:
                #                 stack.append(node.right)
                #         # 将最终的数组翻转
                #         return result[::-1]
# 102. 二叉树的层序遍历#--------队列--------##===================================##===================================##===================================##===================================
class Solution:
    """二叉树层序遍历迭代解法"""
    def levelOrder(self, root: TreeNode) -> List[List[int]]:
        results = []
        if not root:
            return results
        #
        que =[root]##===================================
        while que:
            size = len(que)
            result = []
            for _ in range(size):
                cur = que.pop(0)##===================================
                result.append(cur.val)
                if cur.left:
                    que.append(cur.left)
                if cur.right:
                    que.append(cur.right)
            results.append(result)
        return results####results[::-1]
#103. 二叉树的锯齿形层序遍历
# 给你二叉树的根节点 root ，返回其节点值的 锯齿形层序遍历 。
# （即先从左往右，再从右往左进行下一层遍历，以此类推，层与层之间交替进行）。
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: TreeNode) -> List[List[int]]:
        results = []
        if not root:
            return results
        #
        rev = 0##===================================##===================================
        que =[root]##===================================
        while que:
            size = len(que)
            result = []
            for _ in range(size):
                cur = que.pop(0)##===================================
                result.append(cur.val)
                if cur.left:
                    que.append(cur.left)
                if cur.right:
                    que.append(cur.right)
            # results.append(result)
            results.append(result if not rev else result[::-1])##===================================##===================================
            rev = ~rev##===================================##===================================
        return results####results[::-1]
# 429. N 叉树的层序遍历
class Solution:
    def levelOrder(self, root: 'Node') -> List[List[int]]:
        results = []
        if not root:
            return results
        #
        que =[root]##===================================
        while que:
            size = len(que)
            result = []
            for _ in range(size):
                cur = que.pop(0)##===================================
                result.append(cur.val)
                for child in cur.children:##===================================
                    que.append(child)
            results.append(result)
        return results
987. 二叉树的垂序遍历
给你二叉树的根结点 root ，请你设计算法计算二叉树的 垂序遍历 序列。
对位于 (row, col) 的每个结点而言，其左右子结点分别位于 (row + 1, col - 1) 和 (row + 1, col + 1) 。
树的根结点位于 (0, 0) 。
二叉树的 垂序遍历 从最左边的列开始直到最右边的列结束，按列索引每一列上的所有结点，
形成一个按出现位置从上到下排序的有序列表。
如果同行同列上有多个结点，则按结点的值从小到大进行排序。
返回二叉树的 垂序遍历 序列。
示例 1：
输入：root = [3,9,20,null,null,15,7]
输出：[[9],[3,15],[20],[7]]
解释：
列 -1 ：只有结点 9 在此列中。
列  0 ：只有结点 3 和 15 在此列中，按从上到下顺序。
列  1 ：只有结点 20 在此列中。
列  2 ：只有结点 7 在此列中。
class Solution:
    def verticalTraversal(self, root: TreeNode) -> List[List[int]]:
        nodes = list()
        def dfs(node: TreeNode, row: int, col: int) -> None:
            if not node:
                return
            nodes.append((col, row, node.val))
            dfs(node.left, row + 1, col - 1)
            dfs(node.right, row + 1, col + 1)
        dfs(root, 0, 0)
        nodes.sort()
        ans, lastcol = list(), float("-inf")
        for col, row, value in nodes:
            if col != lastcol:
                lastcol = col
                ans.append(list())
            ans[-1].append(value)
        return ans



# 637. 二叉树的层平均值return [np.mean(i) for i in results]
# 给定一个非空二叉树的根节点 root , 以数组的形式返回每一层节点的平均值。
# 515. 在每个树行中找最大值
# 给定一棵二叉树的根节点 root ，请找出该二叉树中每一层的最大值。
import numpy as np
class Solution:
    def averageOfLevels(self, root: Optional[TreeNode]) -> List[float]:
        results = []
        if not root:
            return results
        #
        que =[root]##===================================
        while que:
            size = len(que)
            result = []
            for _ in range(size):
                cur = que.pop(0)##===================================
                result.append(cur.val)
                if cur.left:
                    que.append(cur.left)
                if cur.right:
                    que.append(cur.right)
            results.append(result)
        return [np.mean(i) for i in results]####return [max(i) for i in results]
                    class Solution:
                        def averageOfLevels(self, root: Optional[TreeNode]) -> List[float]:
                            averages = []
                            queue = [root]
                            while queue:
                                total = 0
                                size = len(queue)
                                for _ in range(size):
                                    node = queue.pop(0)
                                    total += node.val
                                    if node.left:
                                        queue.append(node.left)
                                    if node.right:
                                        queue.append(node.right)
                                averages.append(total / size)
                            return averages
# 二叉树的左视图----第一位
#199. 二叉树的右视图----最后一位
#二叉树root，想象自己站在它的右侧，按照从顶部到底部的顺序，
# 返回从右侧所能看到的节点值。
# 输入:[1,2,3,null,5,null,4]输出: [1,3,4]
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        results = []
        if not root:
            return results
        #
        que =[root]##===================================
        while que:
            size = len(que)
            result = []
            for _ in range(size):
                cur = que.pop(0)##===================================
                result.append(cur.val)
                if cur.left:
                    que.append(cur.left)
                if cur.right:
                    que.append(cur.right)
            results.append(result)
        return [i[-1] for i in results]####[i[0] for i in results]



#116----117. 填充每个节点的下一个右侧节点指针
#117. 填充每个节点的下一个右侧节点指针 II====与上面一样
# 给定一个完美二叉树，其所有叶子节点都在同一层，每个父节点都有两个子节点。二叉树定义如下：
# struct Node {
#   int val;
#   Node *left;
#   Node *right;
#   Node *next;
# }
# 填充它的每个next指针，让这个指针指向其下一个右侧节点。
# 如果找不到则将next指针设置为NULL。
# 初始状态下，所有 next 指针都被设置为 NULL。
# 输入：root = [1,2,3,4,5,6,7]输出：[1,#,2,3,#,4,5,6,7,#]
class Solution:
    def connect(self, root: 'Optional[Node]') -> 'Optional[Node]':
        if not root:
             return root
        #
        queue = [root]##===================================
        while queue:
            size = len(queue)
            for i in range(size): # 开始每一层的遍历
                if i==0:
                    nodePre = queue.pop(0)#记录一层的头结点
                    node = nodePre
                else:
                    node = queue.pop(0)##===================================
                    nodePre.next = node # 本层前一个节点next指向本节点
                    nodePre = nodePre.next
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            nodePre.next = None#本层最后一个节点指向None
        return root
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
#
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
def 翻转__对称__相同的树__子树________中序与后序遍历__最大二叉树__合并二叉树____数组构造____反序列化__验证是不是完全二叉树__(self):
    pass
# 226.翻转二叉树
# #递归法：前序遍历：#递归法--------
# class Solution:
#     def invertTree(self, root: TreeNode) -> TreeNode:
#         if not root:
#             return None
#         root.left, root.right = root.right, root.left #中##===================================
#         self.invertTree(root.left) #左
#         self.invertTree(root.right) #右
#         return root
# #迭代法：深度优先遍历（前序遍历）：#--------栈--------
# class Solution:
#     def invertTree(self, root: TreeNode) -> TreeNode:
#         if not root:
#             return root
#         #
#         st = []##===================================
#         st.append(root)
#         while st:
#             node = st.pop()
#             node.left, node.right = node.right, node.left #中##===================================
#             if node.right:##===================================
#                 st.append(node.right)#右
#             if node.left:
#                 st.append(node.left)#左
#         return root
# 迭代法：广度优先遍历（层序遍历）：#--------队列--------
import collections
class Solution:
    def invertTree(self, root: TreeNode) -> TreeNode:
        # queue = []#collections.deque() #使用deque()
        # if root:
        #     queue.append(root)
        #
        if not root:
            return root
        #
        queue = []#collections.deque() #使用deque()
        queue.append(root)##===================================
        while queue:
            size = len(queue)
            for i in range(size):
                node = queue.pop(0)##===================================
                node.left, node.right = node.right, node.left##===================================
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        return root




#101. 对称二叉树
#递归法：--------复杂，没列出
# class Solution:#--------栈--------
#     def isSymmetric(self, root: TreeNode) -> bool:
#         if not root:
#             return True
#         #
#         st = [] #这里改成了栈
#         st.append(root.left)
#         st.append(root.right)
#         while st:
#             rightNode = st.pop()##===================================##===================================
#             leftNode = st.pop()
#             if not leftNode and not rightNode:
#                 continue##===================================
#             if not leftNode or not rightNode or leftNode.val != rightNode.val:
#                 return False
#             st.append(leftNode.left)
#             st.append(rightNode.right)
#             st.append(leftNode.right)
#             st.append(rightNode.left)
#         return True
#101. 对称二叉树
class Solution:#--------层队列--------
    def isSymmetric(self, root: TreeNode) -> bool:
        if not root:
            return True
        #
        queue = []
        queue.append(root.left) #将左子树头结点加入队列
        queue.append(root.right) #将右子树头结点加入队列
        while queue: #接下来就要判断这这两个树是否相互翻转
            leftNode = queue.pop(0)##===================================##===================================
            rightNode = queue.pop(0)
            if not leftNode and not rightNode: #左节点为空、右节点为空，此时说明是对称的
                continue##===================================
            #左右一个节点不为空，或者都不为空但数值不相同，返回false
            if not leftNode or not rightNode or leftNode.val != rightNode.val:
                return False
            queue.append(leftNode.left) #加入左节点左孩子
            queue.append(rightNode.right) #加入右节点右孩子
            queue.append(leftNode.right) #加入左节点右孩子
            queue.append(rightNode.left) #加入右节点左孩子
        return True
# 100. 相同的树
# 给你两棵二叉树的根节点 p 和 q ，编写一个函数来检验这两棵树是否相同。
# 如果两个树在结构上相同，并且节点具有相同的值，则认为它们是相同的。
class Solution:#----#递归法
    # def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
    def isSameTree(self, node_a, node_b):#判定两棵树是否相同
        if not node_a and not node_b:#两个node都为空为True
            return True
        if not node_a or not node_b:#一方空，一方不空，为False
            return False
        #
        # elif node_a.val != node_b.val:
        #     return False
        # return self.isSameTree(node_a.left, node_b.left)
        #        and self.isSameTree(node_a.right, node_b.right)
        #否则说明两个node都非空，那么如果两个树相等必须满足3个条件，
        #即当前node的值相等，且各自左右子树也对应相等
        return node_a.val == node_b.val and \
               self.isSameTree(node_a.left, node_b.left) and \
               self.isSameTree(node_a.right, node_b.right)
class Solution:#----#递归法
    def isSameTree(self, p: TreeNode, q: TreeNode) -> bool:
        if not p and not q:
            return True
        elif not p or not q:
            return False
        elif p.val != q.val:
            return False
        else:
            return self.isSameTree(p.left, q.left) \
                    and self.isSameTree(p.right, q.right)
#
#
class Solution:#----#栈
    def isSameTree(self, p: TreeNode, q: TreeNode) -> bool:
        if not p and not q:
            return True
        if not p or not q:
            return False
        que = []
        que.append(p)
        que.append(q)
        while que:
            leftNode = que.pop(0)
            rightNode = que.pop(0)
            if not leftNode and not rightNode:
                continue##===================================
            if not leftNode or not rightNode or leftNode.val != rightNode.val:
                return False##===================================
            que.append(leftNode.left)
            que.append(rightNode.left)
            que.append(leftNode.right)
            que.append(rightNode.right)
        return True
        class Solution:#----#时间复杂度：O(\min(m,n))#空间复杂度：O(\min(m,n))
            def isSameTree(self, p: TreeNode, q: TreeNode) -> bool:
                if not p and not q:
                    return True
                if not p or not q:
                    return False
                queue1 = [p]
                queue2 = [q]
                while queue1 and queue2:
                    leftNode = queue1.pop(0)
                    rightNode = queue2.pop(0)
                    if not leftNode and not rightNode:#左节点为空、右节点为空
                        continue##===================================
                    # 左右一个节点不为空，或者都不为空但数值不相同，返回false
                    if not leftNode  or not rightNode   or leftNode.val != rightNode.val:
                        return False##===================================
                    queue1.append(leftNode.left)
                    queue1.append(leftNode.right)
                    queue2.append(rightNode.left)
                    queue2.append(rightNode.right)
                return True####not queue1    and not queue2
        class Solution:
            def isSameTree(self, p: TreeNode, q: TreeNode) -> bool:
                if not p and not q:
                    return True
                if not p or not q:
                    return False
                queue1 = collections.deque([p])
                queue2 = collections.deque([q])
                while queue1 and queue2:
                    node1 = queue1.popleft()
                    node2 = queue2.popleft()
                    if node1.val != node2.val:
                        return False
                    left1, right1 = node1.left, node1.right
                    left2, right2 = node2.left, node2.right
                    if (not left1) ^ (not left2):
                        return False
                    if (not right1) ^ (not right2):
                        return False
                    if left1:
                        queue1.append(left1)
                    if right1:
                        queue1.append(right1)
                    if left2:
                        queue2.append(left2)
                    if right2:
                        queue2.append(right2)
                return not queue1 and not queue2
# 572. 另一棵树的子树
# 给你两棵二叉树root和subRoot。检验root中是否包含和subRoot具有相同结构和节点值的子树
# 如果存在，返回 true ；否则，返回 false 。
# 要判断一个树t是不是树s的子树，那么可以判断t是否和树s的任意子树相等。那么就转化成 100. Same Tree
# --------这个题的做法就是在 s 的每个子节点上，判断该子节点是否和 t 相等。
# 判断两个树是否相等的三个条件是与的关系，即：
# 当前两个树的根节点值相等；
# 并且，s 的左子树和 t 的左子树相等；
# 并且，s 的右子树和 t 的右子树相等。
# 而判断 t 是否为 s 的子树的三个条件是或的关系，即：
# 当前两棵树相等；
# 或者，t 是 s 的左子树；
# 或者，t 是 s 的右子树。
# 判断 是否是相等的树 与 是否是子树 的代码简直是对称美啊~
class Solution:
    # def isSubtree(self, root: TreeNode, subRoot: TreeNode) -> bool:
    def isSubtree(self, s: TreeNode, t: TreeNode) -> bool:
        if not s and not t:
            return True
        if not s or not t:
            return False
        # return self.isSameTree(s, t) or self.isSubtree(s.left, t) or self.isSubtree(s.right, t)
        if self.isSameTree(s, t): #若s和t对应的两棵树相同则返回True
            return True
        # 不然的话就继续探索s的左右子树是否和 t 相等
        return self.isSubtree(s.left, t) or self.isSubtree(s.right, t)
    def isSameTree(self, node_a, node_b):#判定两棵树是否相同
        if not node_a and not node_b:#两个node都为空为True
            return True
        if not node_a or not node_b:#一方空，一方不空，为False
            return False
        #
        # elif node_a.val != node_b.val:
        #     return False
        # return self.isSameTree(node_a.left, node_b.left)
        #        and self.isSameTree(node_a.right, node_b.right)
        #否则说明两个node都非空，那么如果两个树相等必须满足3个条件，
        #即当前 node 的值相等，且各自左右子树也对应相等
        return node_a.val == node_b.val and \
               self.isSameTree(node_a.left, node_b.left) and \
               self.isSameTree(node_a.right, node_b.right)
#比较DFS序列##===================================
class Solution:
    def isSubtree(self, s: TreeNode, t: TreeNode) -> bool:
        return str(s).find(str(t)) != -1
        return str(t) in str(s)
class Solution:
    def isSubtree(self, s: TreeNode, t: TreeNode) -> bool:
        def dfs_sequence(root, li):
            if root is None:
                return li
            # 必须加分隔符，要不然第 176 个用例过不了
            li.append('{' + str(root.val) + '}')
            if root.left is None:
                li.append('LeftNone')
            else:
                dfs_sequence(root.left, li)
            if root.right is None:
                li.append('RightNone')
            else:
                dfs_sequence(root.right, li)
            return li
        s = ','.join(dfs_sequence(s, []))
        t = ','.join(dfs_sequence(t, []))
        return t in s


# 106.从中序与后序遍历序列构造二叉树
class Solution:
    def buildTree(self, inorder: List[int], postorder: List[int]) -> TreeNode:
        # 第一步: 特殊情况讨论: 树为空. (递归终止条件)
        if not postorder:
            return None
        # 第二步: 后序遍历的最后一个就是当前的中间节点.
        root_val = postorder[-1]
        root = TreeNode(root_val)


        # 第三步: 找切割点.
        separator_idx = inorder.index(root_val)
        # 第四步: 切割inorder数组. 得到inorder数组的左,右半边.
        inorder_left = inorder[:separator_idx]
        inorder_right = inorder[separator_idx +1:]

        # 第五步: 切割postorder数组. 得到postorder数组的左,右半边.
        # ⭐️ 重点1: 中序数组大小一定跟后序数组大小是相同的.
        postorder_left = postorder[:len(inorder_left)]
        postorder_right = postorder[len(inorder_left): len(postorder ) -1]

        # 第六步: 递归
        root.left = self.buildTree(inorder_left, postorder_left)##===================================
        root.right = self.buildTree(inorder_right, postorder_right)##===================================
        return root
# 105.从前序与中序遍历序列构造二叉树
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> TreeNode:
        # 第一步: 特殊情况讨论: 树为空. 或者说是递归终止条件
        if not preorder:
            return None
        # 第二步: 前序遍历的第一个就是当前的中间节点.
        root_val = preorder[0]
        root = TreeNode(root_val)


        # 第三步: 找切割点.
        separator_idx = inorder.index(root_val)
        # 第四步: 切割inorder数组. 得到inorder数组的左,右半边.
        inorder_left = inorder[:separator_idx]
        inorder_right = inorder[separator_idx + 1:]

        # 第五步: 切割preorder数组. 得到preorder数组的左,右半边.
        # ⭐️ 重点1: 中序数组大小一定跟前序数组大小是相同的.
        preorder_left = preorder[1: 1 +len(inorder_left)]
        preorder_right = preorder[ 1 +len(inorder_left):]

        # 第六步: 递归
        root.left = self.buildTree(preorder_left, inorder_left)##===================================
        root.right = self.buildTree(preorder_right, inorder_right)##===================================
        return root

# 654. 最大二叉树
class Solution:#//递归法
    def constructMaximumBinaryTree(self, nums: List[int]) -> TreeNode:
        if not nums:
            return None#终止条件
        root = TreeNode(max(nums))   #//新建节点
        p = nums.index(root.val)   #//找到最大值位置
        if p > 0: #//保证有左子树######===================================##===================================##===================================##===================================
            root.left = self.constructMaximumBinaryTree(nums[:p])##===================================
        if p < len(nums): #//保证有右子树
            root.right = self.constructMaximumBinaryTree(nums[p+1:])##===================================
        return root


# 617.合并二叉树----递归法--前序遍历
class Solution:
    def mergeTrees(self, root1: TreeNode, root2: TreeNode) -> TreeNode:
        # 递归终止条件:
        #  但凡有一个节点为空, 就立刻返回另外一个. 如果另外一个也为None就直接返回None.
        if not root1:
            return root2
        if not root2:
            return root1
        # 上面的递归终止条件保证了代码执行到这里root1, root2都非空.
        root1.val += root2.val  # 中
        root1.left = self.mergeTrees(root1.left, root2.left)#左##===================================
        root1.right = self.mergeTrees(root1.right, root2.right)#右##===================================
        return root1  # ⚠️ 注意: 本题我们重复使用了题目给出的节点而不是创建新节点. 节省时间, 空间.
# 617. 合并二叉树----迭代法
class Solution:
    def mergeTrees(self, root1: TreeNode, root2: TreeNode) -> TreeNode:
        if not root1:
            return root2
        if not root2:
            return root1

        queue = []
        queue.append(root1)
        queue.append(root2)
        while queue:
            node1 = queue.pop(0)
            node2 = queue.pop(0)
            # 更新queue
            # 只有两个节点都有左节点时, 再往queue里面放.
            if node1.left and node2.left:
                queue.append(node1.left)##===================================
                queue.append(node2.left)##===================================
            # 只有两个节点都有右节点时, 再往queue里面放.
            if node1.right and node2.right:
                queue.append(node1.right)##===================================
                queue.append(node2.right)##===================================

            # 更新当前节点. 同时改变当前节点的左右孩子.
            node1.val += node2.val
            if not node1.left and node2.left:
                node1.left = node2.left
            if not node1.right and node2.right:
                node1.right = node2.right
        return root1


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class TreeNode:
    def __init__(self, val = 0, left = None, right = None):
        self.val = val
        self.left = left
        self.right = right
####根据数组构建二叉树
def construct_binary_tree(nums: []) -> TreeNode:
    if not nums:
        return None
    # 用于存放构建好的节点
    root = TreeNode(-1)
    Tree = []
    # 将数组元素全部转化为树节点
    for i in range(len(nums)):
        if nums[i]!= -1:
            node = TreeNode(nums[i])
        else:
            node = None
        Tree.append(node)
        if i == 0:
            root = node
    # 直接判断2*i+2<len(Tree)会漏掉2*i+1=len(Tree)-1的情况
    for i in range(len(Tree)):
        if Tree[i] and 2 * i + 1 < len(Tree):
            Tree[i].left = Tree[2 * i + 1]
            if 2 * i + 2 < len(Tree):
                Tree[i].right = Tree[2 * i + 2]
    return root
# 算法:中序遍历二叉树
class Solution:
    def __init__(self):
        self.T = []
    def inorder(self, root: TreeNode) -> []:
        if not root:
            return
        self.inorder(root.left)
        self.T.append(root.val)
        self.inorder(root.right)
        return self.T
# 验证创建二叉树的有效性,二叉排序树的中序遍历应为顺序排列
test_tree = [3, 1, 5, -1, 2, 4 ,6]
root = construct_binary_tree(test_tree)
A = Solution()
print(A.inorder(root))



# 297. 二叉树的序列化与反序列化
class Codec:
    def serialize(self, root):
        vals = []
        def dfs(node):  ##===================================
            if node:
                vals.append(str(node.val))
                dfs(node.left)
                dfs(node.right)
            else:
                vals.append("#")
        dfs(root)  ##===================================
        s = " ".join(vals)####     1 2 # # 3 4 # # 5 # #
        return s


    def deserialize(self, data):
        def redfs():  ##===================================
            if vals:
                val = vals.pop(0)
            else:
                return
            if val == "#":
                return None
            node = TreeNode(int(val))
            node.left = redfs()  ##===================================
            node.right = redfs()  ##===================================
            return node
        vals = data.split(" ")
        return redfs()
# ser = Codec()
# deser = Codec()
# ans = deser.deserialize(ser.serialize(root))



# # BM35 判断是不是完全二叉树----牛客网----
# 判断给定二叉树是否为完全二叉树
# 首先我们需要知道什么是完全二叉树：叶子节点只能出现在最下层和次下层，且最下层的叶子节点集中在树的左部。
# 需要注意的是，满二叉树肯定是完全二叉树，而完全二叉树不一定是满二叉树。
# import queue
# class Solution:
#     def isCompleteTree(self, root: TreeNode) -> bool:
#         # 空树一定是完全二叉树
#         if not root:
#             return True
#         q = queue.Queue()
#         # 根节点先访问
#         q.put(root)
#         # 定义一个首次出现的标记位
#         flag = False
#         # 层次遍历
#         while not q.empty():
#             sz = q.qsize()
#             for i in range(sz):
#                 cur = q.get()
#                 # 标记第一次遇到空节点
#                 if not cur:
#                     flag = True
#                 else:
#                     # 后续访问已经遇到空节点了，说明经过了叶子
#                     if flag:
#                         return False
#                     q.put(cur.left)
#                     q.put(cur.right)
#         return True




def 最大深度__最小深度__完全二叉树的节点个数__左下角的值__左叶子之和__(self):
    pass

#
# 559. N 叉树的最大深度
# 给定一个 N 叉树，找到其最大深度。
# 最大深度是指从根节点到最远叶子节点的最长路径上的节点总数。
# N 叉树输入按层序遍历序列化表示，每组子节点由空值分隔（请参见示例）
class Node:
    def __init__(self, val=None, children=None):
        self.val = val
        self.children = children
class Solution:
    def maxDepth(self, root: 'Node') -> int:
        if root is None:
            return 0
        queue = [root]
        ans = 0
        while queue:
            # queue = [child for node in queue for child in node.children]
            ####
            size = len(queue)
            for i in range(size):
                node = queue.pop(0)
                # if node.children is not None and len(node.children) > 0:
                for child in node.children:
                    if child:
                        queue.append(child)
            ####
            ans += 1
        return ans
####
####
# 104.二叉树的最大深度
# class solution:
#     def maxdepth(self, root: TreeNode) -> int:
#         return self.getdepth(root)
#     def getdepth(self, node):#递归法：--------
#         if not node:
#             return 0
#         leftdepth = self.getdepth(node.left)  # 左
#         rightdepth = self.getdepth(node.right)  # 右
#         depth = 1 + max(leftdepth, rightdepth)  # 中
#         return depth
        class Solution:#广度优先遍历（层序遍历）：#--------层队列--------
            def maxDepth(self, root: TreeNode) -> int:
                if not root:
                    return 0
                #
                queue = []
                queue.append(root)
                #
                depth = 0 #记录深度
                while queue:
                    depth += 1##===================================
                    size = len(queue)
                    for i in range(size):
                        node = queue.pop(0)
                        if node.left:
                            queue.append(node.left)
                        if node.right:
                            queue.append(node.right)
                return depth
class Solution:#广度优先遍历（层序遍历）：#--------层队列--------
    def maxDepth(self, root: TreeNode) -> int:
        if not root:
            return 0
        #
        queue = []
        queue.append(root)
        #
        depth = 1 #记录深度
        while queue:
            size = len(queue)
            for i in range(size):
                node = queue.pop(0)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            depth += 1##===================================
        return depth-1
                    # #559.n叉树的最大深度
                    # class solution:
                    #     def maxdepth(self, root: 'node') -> int:
                    #         if not root:
                    #             return 0
                    #         depth = 0
                    #         for i in range(len(root.children)):
                    #             depth = max(depth, self.maxdepth(root.children[i]))
                    #         return depth + 1
                    # class Solution:#广度优先遍历（层序遍历）：#--------层队列--------
                    #     import collections
                    #     class solution:
                    #         def maxdepth(self, root: 'node') -> int:
                    #             queue = collections.deque()
                    #             if root:
                    #                 queue.append(root)
                    #             depth = 0  # 记录深度
                    #             while queue:
                    #                 size = len(queue)
                    #                 depth += 1
                    #                 for i in range(size):
                    #                     node = queue.popleft()
                    #                     for j in range(len(node.children)):
                    #                         if node.children[j]:
                    #                             queue.append(node.children[j])
                    #             return depth
# 111. 二叉树的最小深度
# class Solution:#递归法：--------
#     def minDepth(self, root: TreeNode) -> int:
#         if not root:
#             return 0
#         if not root.left and not root.right:
#             return 1
#
#         min_depth = 10**9
#         if root.left:
#             min_depth = min(self.minDepth(root.left), min_depth) # 获得左子树的最小高度
#         if root.right:
#             min_depth = min(self.minDepth(root.right), min_depth) # 获得右子树的最小高度
#         return min_depth + 1
class Solution:#广度优先遍历（层序遍历）：#--------层队列--------
    def minDepth(self, root: TreeNode) -> int:
        if not root:
            return 0
        #
        que = []
        que.append(root)
        #
        res = 1
        while que:
            for _ in range(len(que)):
                node = que.pop(0)
                # 当左右孩子都为空的时候，说明是最低点的一层了，退出
                if not node.left and not node.right:##===================================
                    return res
                if node.left is not None:
                    que.append(node.left)
                if node.right is not None:
                    que.append(node.right)
            res += 1
        return res


#222. 完全二叉树的节点个数
# class Solution:
#     def countNodes(self, root: TreeNode) -> int:
#         return self.getNodesNum(root)
#
#     def getNodesNum(self, cur):
#         if not cur:
#             return 0
#         leftNum = self.getNodesNum(cur.left)  # 左
#         rightNum = self.getNodesNum(cur.right)  # 右
#         treeNum = leftNum + rightNum + 1  # 中
#         return treeNum
#222. 完全二叉树的节点个数
class Solution:#广度优先遍历（层序遍历）：#--------层队列--------
    def countNodes(self, root: TreeNode) -> int:
        if not root:
            return 0
        #
        queue = []
        queue.append(root)
        #
        result = 0
        while queue:
            size = len(queue)
            for i in range(size):
                node = queue.pop(0)
                result += 1#记录节点数量
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
        return result

#513.找树左下角的值#广度优先遍历（层序遍历）：#--------层队列--------
class Solution:
    def findBottomLeftValue(self, root: TreeNode) -> int:
        if not root:
            return 0
        #
        queue = []
        queue.append(root)
        #
        result = 0
        while queue:
            q_len = len(queue)
            for i in range(q_len):
                if i == 0:
                    result = queue[i].val#覆盖了呀##===================================
                cur = queue.pop(0)
                if cur.left:
                    queue.append(cur.left)
                if cur.right:
                    queue.append(cur.right)
        return result

# 404. 左叶子之和
# 递归法：--------复杂，没列出
class Solution:  # --------栈--------
    def sumOfLeftLeaves(self, root: TreeNode) -> int:
        if not root:
            return True
        #
        stack = []
        stack.append(root)
        #
        res = 0
        while stack:
            # 每次都把当前节点的左节点值--加进去.
            cur_node = stack.pop()
            if cur_node.left and not cur_node.left.left and not cur_node.left.right:  ###===================================
                res += cur_node.left.val
            if cur_node.left:
                stack.append(cur_node.left)
            if cur_node.right:
                stack.append(cur_node.right)
        return res

def 平衡二叉树____(self):
    pass
        # 110.平衡二叉树----递归法
        ####
        ####
        # class Solution:
        #     def isBalanced(self, root: TreeNode) -> bool:
        #         if self.get_height(root) != -1:
        #             return True
        #         else:
        #             return False
        #     def get_height(self, root: TreeNode) -> int:
        #         # Base Case
        #         if not root:
        #             return 0
        #         # 左
        #         if (left_height := self.get_height(root.left)) == -1:
        #             return -1
        #         # 右
        #         if (right_height := self.get_height(root.right)) == -1:
        #             return -1
        #         # 中
        #         if abs(left_height - right_height) > 1:
        #             return -1
        #         else:
        #             return 1 + max(left_height, right_height)
# 110.平衡二叉树----迭代法
# 给定一个二叉树，判断它是否是高度平衡的二叉树。
# 本题中，一棵高度平衡二叉树定义为：========最后一层为1
# 一个二叉树每个节点的左右两个子树的高度差的绝对值不超过1。
class Solution:#定义为：二叉树每个节点的左右两个子树的高度差的绝对值不超过1。
    def isBalanced(self, root: TreeNode) -> bool:
        st = []
        if not root:
            return True
        st.append(root)
        while st:
            node = st.pop()#中
            if abs(self.getDepth(node.left) - self.getDepth(node.right)) > 1:
                return False
            if node.left:
                st.append(node.left)#左空节点不入栈）
            if node.right:
                st.append(node.right)#右空节点不入栈）
        return True
    def getDepth(self, root: TreeNode) -> int:
        if not root:
            return 0
        #
        queue = []
        queue.append(root)
        #
        depth = 1 #记录深度
        while queue:
            size = len(queue)
            for i in range(size):
                node = queue.pop(0)
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            depth += 1##===================================
        return depth-1
    # def getDepth(self, cur):
    #     st = []
    #     if cur:
    #         st.append(cur)
    #     depth = 1
    #     result = 0
    #     while st:
    #         node = st.pop()
    #         if node:
    #             st.append(node)  # 中
    #             st.append(None)
    #             depth += 1
    #             if node.right: st.append(node.right)  # 右
    #             if node.left: st.append(node.left)  # 左
    #         else:
    #             node = st.pop()
    #             depth -= 1
    #         result = max(result, depth)
    #     return result





# 94. 二叉树的中序遍历
class Solution:
    def inorderTraversal(self, root: TreeNode) -> List[int]:
        if not root:
            return []
        return self.inorderTraversal(root.left) + [root.val] + self.inorderTraversal(root.right)
# 104. 二叉树的最大深度
class Solution:
 def maxDepth(self, root: TreeNode) -> int:
     if not root:
         return 0
     return 1 + max([self.maxDepth(root.left), self.maxDepth(root.right)])
# 543. 二叉树的直径
# 给定一棵二叉树，你需要计算它的直径长度。一棵二叉树的直径长度是任意两个结点路径长度中的最大值。
# 这条路径可能穿过也可能不穿过根结点。
class Solution:
    def diameterOfBinaryTree(self, root: TreeNode) -> int:
        self.ans = 1
        def depth(root):
            if not root:
                return 0
            L = depth(root.left)
            R = depth(root.right)
            self.ans = max(self.ans,  L+R+1)##===================================
            return 1 + max(L, R)
        depth(root)
        return self.ans - 1
# class Solution:
#     def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
#         self.diameter = 0
#         def getDepth(root):
#             if not root:
#                 return 0
#             left = getDepth(root.left)
#             right = getDepth(root.right)
#             self.diameter = max(self.diameter, left + right)
#             return 1 + max(left, right)
#         getDepth(root)
#         return self.diameter



#563. 二叉树的坡度
# #给你一个二叉树的根节点 root ，计算并返回 整个树 的坡度 。
# 一个树的 节点的坡度 定义即为，该节点左子树的节点之和和右子树节点之和的 差的绝对值。
# 如果没有左子树的话，左子树的节点之和为0；没有右子树的话也是一样。空结点的坡度是0 。
# 整个树 的坡度就是其所有节点的坡度之和。
class Solution:
    def findTilt(self, root: Optional[TreeNode]) -> int:
        def search(root: TreeNode) -> (int, int):#返回节点和累积坡度
            if not root:
                return 0, 0
            else:
                sl, pl = search(root.left)#递归求解子问题
                sr, pr =search(root.right)#递归求解子问题
                return sr    +sl    +root.val,
                       abs(sl-sr)    +pl    +pr#跟节点的节点和
        _, p = search(root)
        return p
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
#
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
def 路径__路径数字之和____节点属性________653两数之和IV_输入二叉搜索树____xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx(self):
    pass
# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
653两数之和IV_输入二叉搜索树
二叉搜索树root和一个目标结果k，如果存在两个元素且它们的和等于给定的目标结果，则返回true。
输入: root = [5,3,6,2,4,null,7], k = 9
输出: true
输入: root = [5,3,6,2,4,null,7], k = 28
输出: false
class Solution:
    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:
        if not root:
            return False
        #
        result = set()##===================================
        que = [root]
        while que:
            size = len(que)
            # result = []
            for _ in range(size):
                node = que.pop(0)
                if k - node.val in result:##===================================
                    return True
                result.add(node.val)
                if node.left:
                    que.append(node.left)
                if node.right:
                    que.append(node.right)
        return False


# 257. 二叉树的所有路径
                    # class Solution:#--------递归--------栈一起使用--------
                    #     def binaryTreePaths(self, root: TreeNode) -> List[str]:
                    #         if not root:
                    #             return
                    #         #
                    #         path=[]
                    #         res=[]#====
                    #         def backtrace(root, path):
                    #             path.append(root.val)
                    #             if (not root.left) and (not root.right):#叶子节点##===================================##===================================
                    #                res.append(path[:])#====
                    #             #
                    #             ways=[]#栈##===================================
                    #             if root.right:
                    #                 ways.append(root.right)##===================================
                    #             if root.left:
                    #                 ways.append(root.left)
                    #             for way in ways:
                    #                 backtrace(way,path)##===================================##===================================
                    #                 path.pop()
                    #         backtrace(root,path)
                    #         return ["->".join(list(map(str,i))) for i in res]
        # class Solution: # --------递归--------栈一起使用--------
        #     def binaryTreePaths(self, root: TreeNode) -> List[str]:
        #         def traversal(cur: TreeNode, path: str, result: List[str]) -> None:
        #             path += str(cur.val)
        #             # 若当前节点为leave，直接输出
        #             if not cur.left and not cur.right:
        #                 result.append(path)
        #             if cur.left:
        #                 # + '->' 是隐藏回溯
        #                 traversal(cur.left, path + '->', result)
        #             if cur.right:
        #                 traversal(cur.right, path + '->', result)
        #         path = ''
        #         result = []
        #         if not root: return result
        #         traversal(root, path, result)
        #         return result
# class Solution: # --------递归--------栈一起使用--------
#     def binaryTreePaths(self, root: TreeNode) -> List[str]:
#         def backtrace(cur_node):
#             if (not cur_node.left) and (not cur_node.right):#叶子节点##===================================#
#                 res.append(path[:])  # ====
#             if cur_node.left:
#                 path.append(cur_node.left.val)
#                 backtrace(cur_node.left)
#                 path.pop()
#             if cur_node.right:
#                 path.append(cur_node.right.val)
#                 backtrace(cur_node.right)
#                 path.pop()
#
#         res, path = [], []
#         if not root:
#             return []
#         path.append(root.val)
#         backtrace(root)
#         return ["->".join(list(map(str, i))) for i in res]
# 257. 二叉树的所有路径
import copy
class Solution: # --------递归--------栈一起使用--------
    def binaryTreePaths(self, root: TreeNode) -> List[str]:
        res = []
        path = []
        def backtrace(root):
            nonlocal res
            if not root:
                return#节点空则返回
            path.append(root.val)#===================================
            if not root.left and not root.right:#遇到了叶子节点##===================================
                res.append(copy.deepcopy(path))##========
            if root.left:#左子树不空
                backtrace(root.left)
            if root.right:#右子树不空
                backtrace(root.right)
            path.pop()#===================================
        backtrace(root)
        print(res)
        return ["->".join(list(map(str, i))) for i in res]
#129. 求根节点到叶节点数字之和
# 给你一个二叉树的根节点 root ，树中每个节点都存放有一个 0 到 9 之间的数字。
# 每条从根节点到叶节点的路径都代表一个数字：
# 例如，从根节点到叶节点的路径 1 -> 2 -> 3 表示数字 123 。
# 计算从根节点到叶节点生成的 所有数字之和。叶节点 是指没有子节点的节点。
class Solution:#--------递归--------栈一起使用--------
    def sumNumbers(self, root: TreeNode) -> int:
        res = []
        path = []
        def backtrace(root):
            nonlocal res
            if not root:
                return#节点空则返回
            path.append(root.val)#===================================
            if not root.left and not root.right:#遇到了叶子节点##===================================
                res.append(get_sum(path))##========
            if root.left:#左子树不空
                backtrace(root.left)
            if root.right: # 右子树不空
                backtrace(root.right)
            path.pop()#===================================
        def get_sum(arr):
            s = 0
            for i in range(len(arr)):
                s = s * 10 + arr[i]
            return s
        backtrace(root)
        return sum(res)#res




#0112.路径总和----是否有----
#给你二叉树的根节点 root 和一个表示目标和的整数 targetSum。
#判断该树中是否存在根节点到叶子节点的路径，这条路径上所有节点值相加等于目标和targetSum
# 如果存在，返回 true ；否则，返回 false 。
# 叶子节点 是指没有子节点的节点。
# class Solution:#--------栈--------
#     def hasPathSum(self, root: TreeNode, targetsum: int) -> bool:
#         if not root:
#             return False
#         stack = []#[(当前节点，路径数值), ...]
#         stack.append((root, root.val))
#         while stack:
#             cur_node, path_sum = stack.pop()##===================================
#             if not cur_node.left and not cur_node.right and path_sum == targetsum:#叶子节点##===================================
#                 return True
#             if cur_node.left:#左
#                 stack.append((cur_node.left,  path_sum+cur_node.left.val))
#             if cur_node.right:#右
#                 stack.append((cur_node.right,  path_sum+cur_node.right.val))##===================================
#         return False
class Solution:#--------递归--------栈一起使用--------
    def hasPathSum(self, root: TreeNode, targetsum: int) -> bool:
        res = []
        path = []
        def backtrace(root):
            nonlocal res
            if not root:
                return#节点空则返回
            path.append(root.val)#===================================
            if not root.left and not root.right:#遇到了叶子节点##===================================
                res.append(sum(path))##========
                return
            if root.left:#左子树不空
                backtrace(root.left)
            if root.right:#右子树不空
                backtrace(root.right)
            path.pop()#===================================
        backtrace(root)
        return targetsum in res
# 0113.路径总和-ii
#给你二叉树的根节点root 和targetSum，找出所有从根节点到叶子节点路径总和等于给定目标和的路径。
#叶子节点 是指没有子节点的节点。
#输入：root = [5,4,8,11,null,13,4,7,2,null,null,5,1], targetSum = 22输出：[[5,4,11,2],[5,8,4,5]]
# class Solution:  # --------递归--------栈一起使用--------
#     def pathSum(self, root: TreeNode, targetsum: int) -> list[list[int]]:
#         def traversal(cur_node, remain):
#             if not cur_node.left and not cur_node.right and remain == 0:#叶子节点##===================================##===================================
#                 result.append(path[:])
#                 return
#             if not cur_node.left and not cur_node.right:# 叶子节点##===================================##===================================
#                 return
#             if cur_node.left:
#                 path.append(cur_node.left.val)
#                 remain -= cur_node.left.val
#                 traversal(cur_node.left, remain)
#                 path.pop()
#                 remain += cur_node.left.val
#             if cur_node.right:
#                 path.append(cur_node.right.val)
#                 remain -= cur_node.right.val
#                 traversal(cur_node.right, remain)
#                 path.pop()
#                 remain += cur_node.right.val
#
#         result, path = [], []  # ====
#         if not root:
#             return []
#         path.append(root.val)
#         traversal(root, targetsum - root.val)
#         return result
#给你二叉树的根节点root 和一个整数目标和targetSum，
# 找出所有从根节点到叶子节点路径总和等于给定目标和的路径。
#叶子节点 是指没有子节点的节点
import copy
class Solution:#--------递归--------栈一起使用--------
    def pathSum(self, root: TreeNode, targetsum: int) -> bool:
        res = []
        path = []
        def backtrace(root):
            nonlocal res
            if not root:
                return#节点空则返回
            path.append(root.val)#===================================
            if not root.left and not root.right:#遇到了叶子节点##===================================
                res.append((sum(path),  copy.deepcopy(path)))##========
            if root.left:#左子树不空
                backtrace(root.left)
            if root.right:#右子树不空
                backtrace(root.right)
            path.pop()#===================================
        backtrace(root)
        return [i[1]  for i in res if i[0]==targetsum]
####
####二叉树中的最小路径和
要找到二叉树中的最小路径，你可以使用深度优先搜索（DFS）来遍历树，
并记录从根节点到叶子节点的所有路径。
然后，找到路径中权值之和最小的路径即可。
class TreeNode:
    def __init__(self, value):
        self.val = value
        self.left = None
        self.right = None
def minPathSum(root):
    if not root:
        return 0
    def dfs(node):
        if not node:
            return []
        if not node.left and not node.right:
            return [[node.val]]

        left_paths = dfs(node.left)
        right_paths = dfs(node.right)
        all_paths = left_paths + right_paths
        min_path = min(all_paths, key=lambda x: sum(x))
        for path in all_paths:
            if sum(path) == sum(min_path):
                min_path = path
                break
        return [[node.val] + path for path in min_path]
    paths = dfs(root)
    min_path = min(paths, key=lambda x: sum(x))
    return min_path
# 示例用法
root = TreeNode(10)
root.left = TreeNode(5)
root.right = TreeNode(15)
root.left.left = TreeNode(2)
root.left.right = TreeNode(7)
root.right.right = TreeNode(20)
print(minPathSum(root))  # 输出最小路径的节点值列表
在这个示例中，我们定义了一个TreeNode类来表示二叉树节点。
然后我们使用深度优先搜索DFS来遍历树，并找到从根节点到叶子节点的所有路径。
最后，我们找到路径中权值之和最小的路径，并返回该路径上的节点值列表。


# 437. 路径总和 III
# 给定一个二叉树的根节点 root ，和一个整数 targetSum ，
# 求该二叉树里节点值之和等于 targetSum 的 路径 的数目。
# 路径 不需要从根节点开始，也不需要在叶子节点结束，
# 但是路径方向必须是向下的（只能从父节点到子节点）。
class Solution:
    def pathSum(self, root: TreeNode, sum: int) -> int:
        self.cnt = 0
        def helper(root):
            if not root:
                return []
            tmp = [root.val] + [root.val+i for i in helper(root.left)] + \
                               [root.val+i for i in helper(root.right)]
            for v in tmp:
                if v == sum:
                    self.cnt += 1
            return tmp
        helper(root)
        return self.cnt
# 124. 二叉树中的最大路径和--困难
#路径 被定义为一条从树中任意节点出发，沿父节点-子节点连接，达到任意节点的序列。
# 同一个节点在一条路径序列中 至多出现一次 。该路径 至少包含一个 节点，且不一定经过根节点。
# 路径和 是路径中各节点值的总和。
# 给你一个二叉树的根节点 root ，返回其 最大路径和 。
class Solution:
    def __init__(self):
        self.maxSum = float("-inf")
    def maxPathSum(self, root: TreeNode) -> int:
        def maxGain(node):
            if not node:
                return 0
            # 递归计算左右子节点的最大贡献值
            # 只有在最大贡献值大于 0 时，才会选取对应子节点
            leftGain = max(maxGain(node.left), 0)##===================================
            rightGain = max(maxGain(node.right), 0)##===================================
            # 节点的最大路径和取决于该节点的值与该节点的左右子节点的最大贡献值
            priceNewpath = node.val + leftGain + rightGain
            # 更新答案
            self.maxSum = max(self.maxSum, priceNewpath)
            #
            #
            # 返回节点的最大贡献值
            return node.val + max(leftGain, rightGain)##===================================
        maxGain(root)
        return self.maxSum
#124. 二叉树中的最大路径和
# 路径 被定义为一条从树中任意节点出发，沿父节点-子节点连接，达到任意节点的序列。
# 同一个节点在一条路径序列中 至多出现一次 。该路径 至少包含一个 节点，且不一定经过根节点。
# 路径和 是路径中各节点值的总和。
# 给你一个二叉树的根节点 root ，返回其 最大路径和 。
class Solution:
    def maxPathSum(self, root: TreeNode) -> int:
        maxSum = float("-inf")
        def maxGain(node):
            nonlocal maxSum
            if not node:
                return 0
            #只有在最大贡献值大于 0 时，才会选取对应子节点
            leftGain = max(maxGain(node.left), 0)##===================================
            rightGain = max(maxGain(node.right), 0)##===================================
            # 节点的最大路径和取决于该节点的值与该节点的左右子节点的最大贡献值
            maxSum = max(maxSum,    node.val + leftGain + rightGain)
            #
            # 返回节点的最大贡献值
            return node.val + max(leftGain, rightGain)##===================================
        maxGain(root)
        return maxSum




####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
#
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
def xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx(self):
    pass
def xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx(self):
    pass
def xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx(self):
    pass
def xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx(self):
    pass
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
#
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
def ________________二叉树____动态规划________________(self):
    pass
# 96.不同的二叉搜索树
# 力扣题目链接(opens new window)
# 给定一个整数 n，求以 1 ... n 为节点组成的二叉搜索树有多少种？
class Solution:##===================================
    def numTrees(self, n: int) -> int:
        dp = [0] * (n + 1)
        dp[0], dp[1] = 1, 1
        for i in range(2, n+1):
            for j in range(1, i+1):
                dp[i] += dp[j-1] * dp[i-j]
        return dp[-1]
# # 考虑到根节点的左右子树也均为二叉搜索树，因此可以用递归：k为节点时，左子树为1...(k-1)，右子树为(k+1)...n。
# class Solution:
#     def numTrees(self, n: int) -> int:
#         dp = [0] * (n+1)
#         dp[0] = 1
#         dp[1] = 1
#         for i in range(1,n+1):
#             cnt = 0
#             for k in range(1,i+1):
#                 cnt += dp[k-1]*dp[i-k]
#             dp[i] = cnt
#         return dp[n]
#337打家劫舍3##===================================




def 构造二叉搜索树__验证二叉搜索树____xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx(self):
    pass
#剑指 Offer 33. 二叉搜索树的后序遍历序列----验证是否为
# 输入一个整数数组，判断该数组是不是某二叉搜索树的后序遍历结果
# 是返回 true，否返回 false。假设输入数组的任意两个数字互不相同
# 参考以下这颗二叉搜索树：
#      5
#     / \
#    2   6
#   / \
#  1   3
# 示例 1：
# 输入: [1,6,3,2,5]
# 输出: false
class Solution:#方法一：递归分治O(N)--O(N)
    def verifyPostorder(self, postorder: List[int]) -> bool:
        def check_postorder(left, right):
            if left >= right:
                return True
            root_value = postorder[right]
            p = left
            while postorder[p] < root_value:
                p += 1
            boundary = p
            while postorder[p] > root_value:
                p += 1
            return p == right and check_postorder(left, boundary - 1)\
                               and check_postorder(boundary, right - 1)
        return check_postorder(0, len(postorder)-1)
class Solution:#方法二：辅助单调栈O(N^2)--O(N)
    def verifyPostorder(self, postorder: List[int]) -> bool:
        root = float("+inf")
        stack = []
        for i in range(len(postorder)-1, -1, -1):
            if postorder[i] > root:
                return False
            while(stack and postorder[i] < stack[-1]):
                root = stack.pop()
            stack.append(postorder[i])
        return True
s = [1,3,2,6,5]
res = Solution().verifyPostorder(s)
print(res)#True



#98. 验证二叉搜索树
#节点的左子树只包含小于当前节点的数。
# 节点的右子树只包含大于当前节点的数。
# 所有左子树和右子树自身必须也是二叉搜索树。
####递归 - 利用BST中序遍历特性,把树"压缩"成数组
class Solution:# --------递归法
    def isValidBST(self, root: TreeNode) -> bool:
        # 思路: 利用BST中序遍历的特性.
        # 中序遍历输出的二叉搜索树节点的数值是有序序列
        def __traverse(root: TreeNode) -> None:
            # nonlocal candidate_list
            if not root:
                return
            __traverse(root.left)
            candidate_list.append(root.val)##===================================##===================================
            __traverse(root.right)
        def __is_sorted(nums: list) -> bool:
            for i in range(1, len(nums)):
                if nums[i] <= nums[i - 1]:#定义二叉搜索树中不能有重复元素
                    return False
            return True
        candidate_list = []
        __traverse(root)
        res = __is_sorted(candidate_list)
        return res
# class Solution:# --------递归法
#     def isValidBST(self, root: Optional[TreeNode]) -> bool:
#         # 规律: BST的中序遍历节点数值是从小到大.
#         cur_max = -float("INF")
#         def __isValidBST(root: TreeNode) -> bool:
#             nonlocal cur_max
#             if not root:
#                 return True
#
#             is_left_valid = __isValidBST(root.left)
#             if cur_max < root.val:
#                 cur_max = root.val
#             else:
#                 return False
#             is_right_valid = __isValidBST(root.right)
#             return is_left_valid and is_right_valid
#         return __isValidBST(root)




# 108. 将有序数组转换为二叉搜索树
class Solution:# --------递归法 - 有返回值
    def sortedArrayToBST(self, nums: List[int]) -> TreeNode:
        def buildaTree(left,right):
            if left > right:##===================================
                return None#左闭右闭的区间，当区间 left > right的时候，就是空节点,当left = right的时候，不为空
            mid = left + (right - left) // 2 #保证数据不会越界
            val = nums[mid]
            root = TreeNode(val)
            #
            root.left = buildaTree(left,mid-1)##===================================
            root.right = buildaTree(mid+1,right)##===================================
            return root
        root = buildaTree(0,len(nums) - 1)  #左闭右闭区间
        return root
#109. 将有序链表转换为二叉搜索树
class Solution:
    def sortedListToBST(self, head: Optional[ListNode]) -> Optional[TreeNode]:
        def getMedian(left: ListNode, right: ListNode) -> ListNode:
            fast = slow = left
            while fast != right and fast.next != right:
                fast = fast.next.next##===================================
                slow = slow.next##===================================
            return slow

        def buildTree(left: ListNode, right: ListNode) -> TreeNode:
            if left == right:
                return None
            mid = getMedian(left, right)
            root = TreeNode(mid.val)
            #
            root.left = buildTree(left, mid)
            root.right = buildTree(mid.next, right)
            return root
        return buildTree(head, None)




# 114. 二叉树展开为链表
# 给你二叉树的根结点 root ，请你将它展开为一个单链表：
# 展开后的单链表应该同样使用 TreeNode ，
# 其中 right 子指针指向链表中下一个结点，而左子指针始终为 null 。
# 展开后的单链表应该与二叉树 先序遍历 顺序相同。
# 方法一：前序遍历
class Solution:
    def flatten(self, root: TreeNode) -> None:
        result = []
        def traversal(root: TreeNode):
            if root == None:
                return
            result.append(root)#前序root.val##===================================
            traversal(root.left)#左
            traversal(root.right)#右
        traversal(root)
        #
        size = len(result)
        for i in range(1, size):
            prev, curr = result[i - 1], result[i]
            prev.left = None
            prev.right = curr
# 426.将二叉搜索树转化为排序的双向链表----####已打印
#https://blog.csdn.net/weixin_35196629/article/details/112781215
# 写法一：用栈(非递归)
"""
# Definition for a Node.
class Node:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
"""
class Solution:
    def treeToDoublyList(self, root: 'Node') -> 'Node':
        if not root: return
        # 当一个中间节点
        head = Node(-1, None, None)
        # 记录为先前节点,找到下一个节点才能串起来
        prev = head
        # 中序遍历的非递归
        stack = []
        p = root
        while p or stack:
            while p:
                stack.append(p)
                p = p.left
            p = stack.pop()
            # 改变左右方向
            prev.right = p
            p.left = prev
            # 改变先前节点
            prev = p
            p = p.right
        # 将head 删掉
        head.right.left = prev
        prev.right = head.right
        return head.right
# 写法二：递归
class Solution:
    def treeToDoublyList(self, root: 'Node') -> 'Node':
        if not root: return
        # 当一个中间节点
        head = Node(-1, None, None)
        # 记录为先前节点,找到下一个节点才能串起来
        prev = head

        # 中序遍历的递归
        def inorder(root):
            nonlocal prev
            if not root:
                return
            inorder(root.left)
            prev.right = root
            root.left = prev
            prev = prev.right
            inorder(root.right)

        inorder(root)
        # 将head 删掉
        head.right.left = prev
        prev.right = head.right
        return head.right



#1382.将二叉搜索树变平衡
# 给你一棵二叉搜索树，请你返回一棵 平衡后 的二叉搜索树，新生成的树应该与原来的树有着相同的节点值。
class Solution:
    def balanceBST(self, root: TreeNode) -> TreeNode:
        res = []
        # 有序树转成有序数组##===================================
        def traversal(cur: TreeNode):
            if not cur: return
            traversal(cur.left)
            res.append(cur.val)
            traversal(cur.right)
        ####
        # 有序数组转成平衡二叉树##===================================
        def getTree(nums: List, left, right):
            if left > right: return
            mid = left + (right -left) // 2
            root = TreeNode(nums[mid])
            root.left = getTree(nums, left, mid - 1)
            root.right = getTree(nums, mid + 1, right)
            return root
        traversal(root)
        return getTree(res, 0, len(res) - 1)


# 538. 把二叉搜索树转换为累加树
class Solution:
    def convertBST(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        def buildalist(root):
            if not root:
                return None
            buildalist(root.right)#右中左遍历##===================================

            root.val += self.pre
            self.pre = root.val

            buildalist(root.left)##===================================
        self.pre = 0#记录前一个节点的数值
        buildalist(root)
        return root

####=================================================X==================================================================================
####=================================================X==================================================================================
####=================================================X==================================================================================
####=================================================X==================================================================================
def 构造二叉搜索树____增删改查xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx(self):
    pass
# 701. 二叉搜索树中的插入操作
class Solution:# --------递归法 - 有返回值
    def insertIntoBST(self, root: TreeNode, val: int) -> TreeNode:
        if root is None:
            return TreeNode(val) # 如果当前节点为空，也就意味着val找到了合适的位置，此时创建节点直接返回。
        if root.val < val:
            root.right = self.insertIntoBST(root.right, val)#递归创建右子树##===================================
        if root.val > val:
            root.left = self.insertIntoBST(root.left, val)#递归创建左子树##===================================
        return root
class Solution:# --------迭代法
    def insertIntoBST(self, root: TreeNode, val: int) -> TreeNode:
        if not root:
            return TreeNode(val)
        parent = None
        cur = root

        # 用while循环不断地找新节点的parent
        while cur:
            if cur.val < val:
                parent = cur
                cur = cur.right
            elif cur.val > val:
                parent = cur##===================================
                cur = cur.left
        # 运行到这意味着已经跳出上面的while循环,
        # 同时意味着新节点的parent已经被找到.
        # parent已被找到, 新节点已经ready. 把两个节点黏在一起就好了.
        if parent.val > val:
            parent.left = TreeNode(val)
        else:
            parent.right = TreeNode(val)
        return root
####===================================================================================================================================
# 450. 删除二叉搜索树中的节点
class Solution:# --------递归法-有返回值
    def deleteNode(self, root: TreeNode, key: int) -> TreeNode:
        if not root: return root  #第一种情况：没找到删除的节点，遍历到空节点直接返回了
        if root.val == key:
            if not root.left and not root.right:  #第二种情况：左右孩子都为空（叶子节点），直接删除节点， 返回NULL为根节点
                del root
                return None
            if not root.left and root.right:  #第三种情况：其左孩子为空，右孩子不为空，删除节点，右孩子补位 ，返回右孩子为根节点
                tmp = root
                root = root.right
                del tmp
                return root
            if root.left and not root.right:  #第四种情况：其右孩子为空，左孩子不为空，删除节点，左孩子补位，返回左孩子为根节点
                tmp = root
                root = root.left
                del tmp
                return root
            else:  #第五种情况：左右孩子节点都不为空，则将删除节点的左子树放到删除节点的右子树的最左面节点的左孩子的位置
                v = root.right
                while v.left:
                    v = v.left
                v.left = root.left
                tmp = root
                root = root.right
                del tmp
                return root
        if root.val > key: root.left = self.deleteNode(root.left,key)  #左递归##===================================
        if root.val < key: root.right = self.deleteNode(root.right,key)  #右递归##===================================
        return root
####===================================================================================================================================
# 669. 修剪二叉搜索树
class Solution:# --------递归法-有返回值
    def trimBST(self, root: TreeNode, low: int, high: int) -> TreeNode:
        if not root:
            return None
        # 单层递归逻辑
        if root.val < low:
            # 若当前root节点小于左界：只考虑其右子树，用于替代更新后的其本身，抛弃其左子树整体
            return self.trimBST(root.right, low, high)
        if high < root.val:
            # 若当前root节点大于右界：只考虑其左子树，用于替代更新后的其本身，抛弃其右子树整体
            return self.trimBST(root.left, low, high)

        if low <= root.val <= high:
            root.left = self.trimBST(root.left, low, high)##===================================
            root.right = self.trimBST(root.right, low, high)##===================================
            # 返回更新后的剪枝过的当前节点root
            return root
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
def __700二叉搜索树中的搜索__最近公共祖先___二叉搜索树的最小绝对差__二叉搜索树的第k大节点__xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx(self):
    pass
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
#
#700. 二叉搜索树中的搜索
class searchBST:#----递归法
    def searchBST(self, root: TreeNode, val: int) -> TreeNode:
        # 为什么要有返回值:
        #   因为搜索到目标节点就要立即return，
        #   这样才是找到节点就返回（搜索某一条边），如果不加return，就是遍历整棵树了。
        if not root or root.val == val:
            return root
        #
        if root.val > val:
            return self.searchBST(root.left, val)
        if root.val < val:
            return self.searchBST(root.right, val)
class searchBST:#----迭代法
    def searchBST(self, root: TreeNode, val: int) -> TreeNode:
        while root is not None:
            if val < root.val:
                root = root.left##===================================
            elif val > root.val:
                root = root.right##===================================
            else:
                return root
        return root


####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
#
#236. 二叉树的最近公共祖先
class Solution:# --------递归法
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        if not root or root == p or root == q:
            return root
        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)
        if left and right:
            return root
        if left:
            return left
        return right
# 235. 二叉搜索树的最近公共祖先
class Solution:# --------递归法
    # def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
    #     if root.val > p.val and root.val > q.val:
    #         return self.lowestCommonAncestor(root.left, p, q)
    #     if root.val < p.val and root.val < q.val:
    #         return self.lowestCommonAncestor(root.right, p, q)
    #     return root
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        if not root:
             return root#//中
        if root.val >p.val and root.val > q.val:
            return self.lowestCommonAncestor(root.left,p,q)#//左
        elif root.val < p.val and root.val < q.val:
            return self.lowestCommonAncestor(root.right,p,q)#//右
        else:
            return root
class Solution:#----迭代法
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        while True:
            if root.val > p.val and root.val > q.val:
                root = root.left
            elif root.val < p.val and root.val < q.val:
                root = root.right
            else:
                return root
# class Solution {# --------迭代法c++版本
# public:
#     TreeNode* lowestCommonAncestor(TreeNode* root, TreeNode* p, TreeNode* q) {
#         while(root) {
#             if (root->val > p->val && root->val > q->val) {
#                 root = root->left;
#             } else if (root->val < p->val && root->val < q->val) {
#                 root = root->right;
#             } else return root;
#         }
#         return NULL;
#     }
# };


####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
####===================================================================================================================================
#
#530. 二叉搜索树的最小绝对差
class Solution:# --------递归法
    def getMinimumDifference(self, root: TreeNode) -> int:
        res = []
        def buildaList(root):
            if not root:
                return None
            if root.left:#左
                buildaList(root.left)
            res.append(root.val)#中##===================================
            if root.right:#右
                buildaList(root.right)
            return res
        buildaList(root)
        r = float("inf")
        for i in range(len(res) - 1):  # // 统计有序数组的最小差值
            r = min(abs(res[i] - res[i + 1]), r)
        return r
        # class Solution:#----迭代法-中序遍历
        #     def getMinimumDifference(self, root: TreeNode) -> int:
        #         stack = []
        #         cur = root
        #         pre = None
        #         result = float('inf')
        #         while cur or stack:
        #             if cur: # 指针来访问节点，访问到最底层
        #                 stack.append(cur)
        #                 cur = cur.left
        #             else: # 逐一处理节点
        #                 cur = stack.pop()
        #                 if pre: # 当前节点和前节点的值的差值
        #                     result = min(result, cur.val - pre.val)
        #                 pre = cur
        #                 cur = cur.right
        #         return result




#剑指 Offer 54. 二叉搜索树的第k大节点
# 给定一棵二叉搜索树，请找出其中第 k 大的节点的值。
class Solution:
    def kthLargest(self, root: TreeNode, k: int) -> int:
        res = []
        def buildaList(root):
            if not root:
                return None
            if root.left:#左
                buildaList(root.left)
            res.append(root.val)#中##===================================
            if root.right:#右
                buildaList(root.right)
            return res
        buildaList(root)
        return res[::-1][k-1]




        # 501. 二叉搜索树中的众数
        # class Solution:# --------递归法
        #     def findMode(self, root: TreeNode) -> List[int]:
        #         if not root: return
        #         self.pre = root
        #         self.count = 0   //统计频率
        #         self.countMax = 0  //最大频率
        #         self.res = []
        #         def findNumber(root):
        #             if not root: return None  // 第一个节点
        #             findNumber(root.left)  //左
        #             if self.pre.val == root.val:  //中: 与前一个节点数值相同
        #                 self.count += 1
        #             else:  // 与前一个节点数值不同
        #                 self.pre = root
        #                 self.count = 1
        #             if self.count > self.countMax:  // 如果计数大于最大值频率
        #                 self.countMax = self.count  // 更新最大频率
        #                 self.res = [root.val]  //更新res
        #             elif self.count == self.countMax:  // 如果和最大值相同，放进res中
        #                 self.res.append(root.val)
        #             findNumber(root.right)  //右
        #             return
        #         findNumber(root)
        #         return self.res
# 501. 二叉搜索树中的众数
class Solution:# --------递归法----自己改写的
    def findMode(self, root: TreeNode) -> List[int]:
        res = []
        def findNumber(root):
            if not root:
                return None
            if root.left:
                findNumber(root.left)
            res.append(root.val)#中##===================================
            if root.right:
                findNumber(root.right)
            return res

        def majorityElement(nums: List[int]):
            convene = {}  # 新建一个hash表来存储每个元素出现的次数
            for num in nums:
                if num in convene:
                    convene[num] += 1
                else:
                    convene[num] = 1
            maxvalue = max(convene.values())
            result = []
            for key, value in convene.items():
                if value == maxvalue:
                    result.append(key)
            return result
        findNumber(root)
        result = majorityElement(res)
        return result
# #迭代法-中序遍历-不使用额外空间，利用二叉搜索树特性
# class Solution:
#     def findMode(self, root: TreeNode) -> List[int]:
#         stack = []
#         cur = root
#         pre = None
#         maxCount, count = 0, 0
#         res = []
#         while cur or stack:
#             if cur:  # 指针来访问节点，访问到最底层
#                 stack.append(cur)
#                 cur = cur.left
#             else:  # 逐一处理节点
#                 cur = stack.pop()
#                 if pre == None:  # 第一个节点
#                     count = 1
#                 elif pre.val == cur.val:  # 与前一个节点数值相同
#                     count += 1
#                 else:
#                     count = 1
#                 if count == maxCount:
#                     res.append(cur.val)
#                 if count > maxCount:
#                     maxCount = count
#                     res.clear()
#                     res.append(cur.val)
#
#                 pre = cur
#                 cur = cur.right
#         return res











