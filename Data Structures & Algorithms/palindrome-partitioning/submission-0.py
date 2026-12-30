class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res=[]
        path=[]
        def dfs(i):
            if i==len(s):
                res.append(path[:])
                return
            for j in range(i,len(s)):
                if self.ispali(s,i,j):
                    path.append(s[i:j+1])
                    dfs(j+1)
                    path.pop()
        dfs(0)
        return res

    def ispali(self,word,l,r):
        while l<r:
            if word[l]!=word[r]:
                return False
            l=l+1
            r=r-1
        return True
    
