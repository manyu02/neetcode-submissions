class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        n=len(digits)
        for i in range(n - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits
            digits[i] = 0
        return [1] + digits
        # ans=[]
        # if digits==n*[9]:
        #     ans.append(1)
        #     for i in range(n):
        #         ans.append(0)
        #     return ans
        # r=n-1
        # while digits[r]==9:
        #     digits[r]=0
        #     r-=1
        # digits[r]+=1
        # return digits
        
            

        