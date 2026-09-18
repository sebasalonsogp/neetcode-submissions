class Solution:
    def countSubstrings(self, s: str) -> int:
        # We know that for an odd-length palindrome, it is symmetrical about the middle pivot.
        # If we start at the middle and expand outwards we can discover all the permutations
        # Now for even palindromes, we can treat the middle two elements as our pivot, almost as if they were one entity, and do the same thing.
        # So we just iterate through the entire string in one pass and perform that exapansion and we get all even and odd palindromes
        res = 0
        for i in range(len(s)):
            l,r = i, i

            while l in range(len(s)) and r<len(s) and s[l]==s[r]:
                res+=1
                l-=1
                r+=1
            
            l,r=i,i+1
            while l in range(len(s)) and r<len(s) and s[l]==s[r]:
                res+=1
                l-=1
                r+=1
        

        return res