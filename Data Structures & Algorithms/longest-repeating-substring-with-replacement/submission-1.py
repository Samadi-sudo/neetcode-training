class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l, r = 0, 0
        k_number = k
        longuest = 0
        while r < len(s):
            longuest = max(longuest, r - l + 1)
            if k_number == 0 and k > 0:
                l += 1
                r = l
                k_number = k
            else:
                if s[r] == s[l]:
                    r += 1
                else:
                    k_number -= 1
                    r += 1
        
        return longuest
