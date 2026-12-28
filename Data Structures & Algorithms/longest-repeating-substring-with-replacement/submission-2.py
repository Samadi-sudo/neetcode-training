class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l, r = 0, 0
        k_number = k
        longuest = 0
        hashmap = {}

        while r < len(s):
            hashmap[s[r]] = hashmap.get(s[r], 0) + 1

            max_freq = max(hashmap.values())

            window_size = r - l + 1
            k_number = window_size - max_freq

            if k_number <= k:
                longuest = max(longuest, window_size)
                r += 1
            else:
                hashmap[s[l]] -= 1
                l += 1
        return longuest
