class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        pairs = {')': '(', ']': '[', '}': '{'}
        for each in s:
            if each in pairs:
                if not stack or stack.pop()!=pairs[each]:
                    return False
            else:
                stack.append(each)
        return len(stack)==0

                
        