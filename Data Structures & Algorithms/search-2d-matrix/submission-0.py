class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        l1,l2=0,0
        r1,r2=len(matrix),len(matrix[0])
        if not matrix or not matrix[0]:
            return False
        while l1<r1:
            mid=(l1+r1-1)//2
            if  matrix[mid][0]<=target and matrix[mid][r2-1]>=target:
                while l2<r2:
                    mid2=(l2+r2-1)//2
                    if matrix[mid][mid2]==target:
                        return True
                    elif matrix[mid][mid2]<target:
                        l2=mid2+1
                    else:
                        r2=mid2
            elif matrix[mid][0]<target and matrix[mid][r2-1]<target:
                l1=mid+1
            else:
                r1=mid
        return False



        