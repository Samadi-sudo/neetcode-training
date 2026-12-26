class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0,0
        charset = set()
        max_lenght = 0
        while r < len(s):
            if s[r] in charset:
                charset.remove(s[l])
                l += 1
            else:
                charset.add(s[r])
                max_lenght = max(max_lenght, r - l + 1)
                r += 1

        return max_lenght
            