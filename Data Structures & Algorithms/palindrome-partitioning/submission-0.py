class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res = []
        cur = []
        def fun(i):
            if i == len(s):
                res.append(cur[:])
                return 
            
            for j in range(i, len(s)):
                tukda = s[i : j + 1]
                # if palindrome
                if tukda == tukda[::-1]:
                    cur.append(tukda)
                    fun(j + 1)
                    cur.pop()
            
        fun(0)
        return res
                


            

