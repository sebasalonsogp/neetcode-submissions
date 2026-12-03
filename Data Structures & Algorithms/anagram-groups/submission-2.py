class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # We group anagrams using a dictionary for having the same freq map

        freqMap = defaultdict(list)

        for s in strs:
            charMap = [0] * 26 #a-z
            for c in s:
                charMap[ord(c)-ord('a')] += 1

            freqMap[tuple(charMap)].append(s)

        return list(freqMap.values())