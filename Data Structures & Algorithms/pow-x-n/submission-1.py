class Solution:
    def myPow(self, x: float, n: int) -> float:
        
        def power(x,n):

            if x==1:
                return 1
            if n == 0:
                return 1
            
            res  = power(x*x, n//2)

            return x * res if n & 1 else res

    
        

        product = power(x,abs(n))

        return product if n >= 0 else 1/product