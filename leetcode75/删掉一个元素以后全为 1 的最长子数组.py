"""给你一个二进制数组 nums ，你需要从中删掉一个元素。

请你在删掉元素的结果数组中，返回最长的且只包含 1 的非空子数组的长度。

如果不存在这样的子数组，请返回 0 。"""
class Solution:
    """1.维护一个只包含1个0的窗口
       2."""
    def longestSubarray(self, nums: list[int]) -> int:
        left = 0
        zero_count = 0
        res = 0
        n = len(nums)
        for right in range(n):
            if nums[right] == 0:
                zero_count += 1
            while zero_count > 1:
                if nums[left] == 0:
                    zero_count -= 1
                left += 1
            if right - left > res:
                res = right - left
        return res

s = Solution()
print(s.longestSubarray([1,0,1,1,0]))
