class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res: list[str] = []
        path: list[str] = []
        def backtrack(opencnt:int,closecnt:int)->None:
            if opencnt==n and closecnt==n:
                res.append("".join(path))
                return
            if opencnt<n:
                path.append("(")
                backtrack(opencnt+1,closecnt)
                path.pop()
            if closecnt<opencnt:
                path.append(")")
                backtrack(opencnt,closecnt+1)
                path.pop()
        backtrack(0, 0)
        return res
        