class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        subset = []

        def fun(openn, close):
            if close == n and openn == n:
                res.append("". join(subset))
                return
            
            # "(" lagao
            if openn < n:
                subset.append("(")
                fun(openn + 1, close)
                subset.pop()
            
            # ")" lagao
            if close < openn:
                subset.append(")")
                fun(openn, close + 1)
                subset.pop()
        
        fun(0, 0)
        return res
        
                


