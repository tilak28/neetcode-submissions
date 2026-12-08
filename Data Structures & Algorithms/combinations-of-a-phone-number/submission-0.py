class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if  not digits:
            return []
        
        mp = {
        "2": "abc",
        "3": "def",
        "4": "ghi",
        "5": "jkl",
        "6": "mno",
        "7": "pqrs",
        "8": "tuv",
        "9": "wxyz",
        }

        res = []
        cur = []

        def fun(i):
            # Base case
            if i == len(digits):
                res.append("".join(cur))
                return
            
            for ch in mp[digits[i]]:
                cur.append(ch)
                fun(i + 1)
                cur.pop()
        
        fun(0)
        return res




        

 
