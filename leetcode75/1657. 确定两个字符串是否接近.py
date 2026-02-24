"""如果可以使用以下操作从一个字符串得到另一个字符串，则认为两个字符串 接近 ：

操作 1：交换任意两个 现有 字符。
例如，abcde -> aecdb
操作 2：将一个 现有 字符的每次出现转换为另一个 现有 字符，并对另一个字符执行相同的操作。
例如，aacabb -> bbcbaa（所有 a 转化为 b ，而所有的 b 转换为 a ）
你可以根据需要对任意一个字符串多次使用这两种操作。

给你两个字符串，word1 和 word2 。如果 word1 和 word2 接近 ，就返回 true ；否则，返回 false 。"""
class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        dict_a = {}
        dict_b = {}
        if len(word1) != len(word2) or set(word1) != set(word2):
            return False
        # if len(set(word1)) != len(set(word2)):
        #     return False
        for w1, w2 in zip(word1, word2):
            dict_a[w1] = dict_a.get(w1, 0) + 1
            dict_b[w2] = dict_b.get(w2, 0) + 1
        if sorted(dict_a.values()) != sorted(dict_b.values()):
            return False
        return True

        


solution = Solution()
print(solution.closeStrings(word1="a", word2="b"))