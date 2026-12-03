class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        n=len(s)
        if n%2!=0:
            return False
        # setA={"(","{","["}
        # setB={")","]","}"}
        # cnt=0
        # for i in s:
        #     if i in setA:
        #         stack.append(i)
        #     if stack and i in setB and stack[-1]==i:
        #         stack.pop()
        # return not stack
        mapping={")":"(","]":"[","}":"{"}
        for char in s:
            if char in mapping:
                top = stack.pop() if stack else '#'
                if mapping[char]!=top:
                    return False
            else:
                stack.append(char)
        return not stack

        