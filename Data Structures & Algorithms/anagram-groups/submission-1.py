class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # We know that each string has a freq map of chars, an anagrams will share that same freq map

        counts = defaultdict(list)
        for word in strs:
            freq = [0] * 26
            for c in word:
                freq[ord(c) - ord('a')] += 1
            
            counts[tuple(freq)].append(word)


        return list(counts.values())