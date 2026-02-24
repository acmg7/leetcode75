"""给定一个整数数组 asteroids，表示在同一行的小行星。数组中小行星的索引表示它们在空间中的相对位置。

对于数组中的每一个元素，其绝对值表示小行星的大小，正负表示小行星的移动方向（正表示向右移动，负表示向左移动）。每一颗小行星以相同的速度移动。

找出碰撞后剩下的所有小行星。碰撞规则：两个小行星相互碰撞，较小的小行星会爆炸。如果两颗小行星大小相同，则两颗小行星都会爆炸。两颗移动方向相同的小行星，永远不会发生碰撞。"""
from collections import deque
class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        if not asteroids:
            return []

        stack = deque()
        for asteroid in asteroids:
            # 标记当前行星是否存活（是否需要入栈）
            alive = True
            # 碰撞条件：栈非空 + 栈顶向右(+) + 当前向左(-)（只有这种情况才会碰撞）
            while stack and stack[-1] > 0 and asteroid < 0:
                top = stack[-1]
                if abs(top) < abs(asteroid):
                    # 栈顶行星更小，被撞毁，继续检查新栈顶
                    stack.pop()
                elif abs(top) > abs(asteroid):
                    # 当前行星更小，被撞毁，标记为死亡，终止循环
                    alive = False
                    break
                else:
                    # 质量相等，互相撞毁：弹出栈顶，标记当前行星死亡，终止循环
                    stack.pop()
                    alive = False
                    break

            # 只有当前行星存活时，才入栈
            if alive:
                stack.append(asteroid)

        return list(stack)
s = Solution()
print(s.asteroidCollision([-2,-1]))
print(s.asteroidCollision([5,10,-5]))
print(s.asteroidCollision([5,-5]))