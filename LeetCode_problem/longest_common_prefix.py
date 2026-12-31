from typing import List


class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:

        prefix = ""

        for i in range(len(strs[0])):

            current_char = strs[0][i]

            for word in strs:

                if i >= len(word) or word[i] != current_char:
                    return prefix

            prefix += current_char

        return prefix


sol = Solution()
strs = ["flower", "flow", "flight"]
print(sol.longestCommonPrefix(strs))
