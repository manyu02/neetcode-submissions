class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        n=len(digits)
        ans=[]
        if digits==n*[9]:
            ans.append(1)
            for i in range(n):
                ans.append(0)
            return ans
        r=n-1
        while digits[r]==9:
            digits[r]=0
            r-=1
        digits[r]+=1
        return digits
        
            

        