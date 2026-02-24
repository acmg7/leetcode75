"""给你一个包含若干星号 * 的字符串 s 。

在一步操作中，你可以：

选中 s 中的一个星号。
移除星号 左侧 最近的那个 非星号 字符，并移除该星号自身。
返回移除 所有 星号之后的字符串。

注意：

生成的输入保证总是可以执行题面中描述的操作。
可以证明结果字符串是唯一的。"""
from collections import deque
class Solution:
    def removeStars(self, s: str) -> str:
        # 初始化空栈
        stack = deque()
        if len(s) == 0: return s
        for s1 in s:
            if s1 =="*" and len(stack) !=0:
                stack.pop()
            else:
                stack.append(s1)
        return "".join(stack)
        #reversed_str = reversed(stack)
        # for dq in stack:
        #     if dq == '*':
        #         stack.pop()
        #         if stack.empty()==False:
        #             stack.pop()

s = Solution()
print(s.removeStars("leet**cod*e"))