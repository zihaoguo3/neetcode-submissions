class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        if len(digits)==0:
            return []
        letter = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "qprs",
            "8": "tuv",
            "9": "wxyz",
        }
        res=[]
        path=[]
        def dfs(i):
            if i==len(digits):
                res.append("".join(path))
                return
            for c in letter[digits[i]]:
                path.append(c)
                dfs(i+1)
                path.pop()
        dfs(0)
        return res
