class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        pos = {}
        ans = -1

        for i in range(len(s)):
            if s[i] not in pos:
                pos[s[i]] = i
            else:
                ans = max(ans, i - pos[s[i]] - 1)

        return ans