class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l, r = 0,1
        max_substring = ""
        max_lenght = 0
        if not len(s):
            return 0
        while r < len(s):
            if s[r] in max_substring:
                max_lenght = max(max_lenght, len(max_substring))
                l = r
                max_substring = s[l]
            else:
                max_substring += s[r]
            
            r += 1
        if max_lenght == 0:
            return 1
        return max_lenght
            