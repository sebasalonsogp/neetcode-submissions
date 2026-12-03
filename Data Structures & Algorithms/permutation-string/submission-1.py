class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k = len(s1)
        n = len(s2)
        if k > n:
            return False

        freqMap = {}
        for ch in s1:
            freqMap[ch] = freqMap.get(ch, 0) + 1

        countMap = {}
        l = 0
        for r in range(n):
            # Add right character
            countMap[s2[r]] = countMap.get(s2[r], 0) + 1

            # Shrink if window too large
            if r - l + 1 > k:
                left_char = s2[l]
                countMap[left_char] -= 1
                if countMap[left_char] == 0:
                    del countMap[left_char]
                l += 1

            # Only compare when window size == k
            if r - l + 1 == k and countMap.items() == freqMap.items():
                return True

        return False