"""有一个自行车手打算进行一场公路骑行，这条路线总共由 n + 1 个不同海拔的点组成。自行车手从海拔为 0 的点 0 开始骑行。

给你一个长度为 n 的整数数组 gain ，其中 gain[i] 是点 i 和点 i + 1 的 净海拔高度差（0 <= i < n）。请你返回 最高点的海拔 。"""
class Solution:
    def largestAltitude(self, gain: List[int]) -> int:
        sum = 0
        maxsum = 0
        for i in range(len(gain)):
            sum += gain[i]
            maxsum = max(sum, maxsum)
        return maxsum