class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res=[]
        def dfs(path, open, close):
            if len(path)==n*2:
                res.append(path[:])
                return 
            for c in "()":
                if c == "(" and open < n:
                    dfs(path + c, open + 1, close)
                if c == ")" and close < open:
                    dfs(path + c, open, close + 1)

        dfs("",0,0)
        return res
            