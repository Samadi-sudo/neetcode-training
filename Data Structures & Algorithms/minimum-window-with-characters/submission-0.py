class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if t == "":
            return ""

        l = 0
        hashmap_t, hashmap_s = {}, {}
        res = [-1,-1]
        res_leght = float('inf')

        for i in t:
            hashmap_t[i] =  1 + hashmap_t.get(i, 0)

        have, need = 0, len(hashmap_t)
        for r in range(len(s)):
            hashmap_s[s[r]] = 1 + hashmap_s.get(s[r], 0)


            if s[r] in hashmap_t and hashmap_t[s[r]] == hashmap_s[s[r]]:
                have += 1

            while have == need:
                if res_leght > (r - l + 1):
                    res_leght = r - l + 1
                    res = [l, r]
                
                hashmap_s[s[l]] -= 1
                if s[l] in hashmap_t and hashmap_s[s[l]] < hashmap_t[s[l]]:
                    have -= 1
                l += 1
        l, r = res

        return s[l:r + 1] if res_leght != float('inf') else ""