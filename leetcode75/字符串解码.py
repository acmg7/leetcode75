"""给定一个经过编码的字符串，返回它解码后的字符串。

编码规则为: k[encoded_string]，表示其中方括号内部的 encoded_string 正好重复 k 次。注意 k 保证为正整数。

你可以认为输入字符串总是有效的；输入字符串中没有额外的空格，且输入的方括号总是符合格式要求的。

此外，你可以认为原始数据不包含数字，所有的数字只表示重复的次数 k ，例如不会出现像 3a 或 2[4] 的输入。

测试用例保证输出的长度不会超过 105。"""

from collections import deque


class Solution:
    def decodeString(self, s: str) -> str:
        # 栈1：存储需要重复的次数（数字）
        num_stack = deque()
        # 栈2：存储待拼接的字符串（处理嵌套）
        str_stack = deque()
        # 当前累积的数字（处理多位数，如123）
        current_num = 0
        # 当前累积的字符串
        current_str = ""

        for char in s:
            # 1. 处理数字（多位数累加：如 '12' → 1*10 + 2 = 12）
            if char.isdigit():
                current_num = current_num * 10 + int(char)
            # 2. 处理左括号：将当前数字和字符串入栈，重置临时变量
            elif char == '[':
                num_stack.append(current_num)
                str_stack.append(current_str)
                current_num = 0  # 重置数字
                current_str = ""  # 重置字符串
            # 3. 处理右括号：弹出数字和字符串，拼接重复后的结果
            elif char == ']':
                # 弹出需要重复的次数
                repeat_times = num_stack.pop()
                # 弹出括号前的前缀字符串
                prev_str = str_stack.pop()
                # 拼接：前缀 + 当前字符串 * 重复次数
                current_str = prev_str + current_str * repeat_times
            # 4. 处理普通字母：直接累加到当前字符串
            elif char.isalpha():
                current_str += char

        # 最终current_str即为完整解码结果
        return current_str
s = Solution()
s.decodeString("[[]]")

