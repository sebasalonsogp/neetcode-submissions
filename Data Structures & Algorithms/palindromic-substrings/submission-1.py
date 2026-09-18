class Solution:
    def countSubstrings(self, s: str) -> int:
        
        cnt = 0
        for i in range(len(s)):

            l,r=i,i
            while l in range(len(s)) and r < len(s) and s[l]==s[r]:
                l-=1
                r+=1
                cnt+=1

            l,r=i,i+1
            while l in range(len(s)) and r < len(s) and s[l]==s[r]:
                l-=1
                r+=1
                cnt+=1


    
        return cnt