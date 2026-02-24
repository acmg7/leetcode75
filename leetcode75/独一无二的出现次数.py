"""给你一个整数数组 arr，如果每个数的出现次数都是独一无二的，就返回 true；否则返回 false。"""
class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        dict_arr = {}
        for a in arr:
            dict_arr[a] = dict_arr.get(a, 0) + 1
        s1 = set(dict_arr.values())
        if len(s1) != len(dict_arr):
            return False
        return True

sol = Solution()
print(sol.uniqueOccurrences([1,2,2,1,1,3]))