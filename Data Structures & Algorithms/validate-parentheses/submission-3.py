class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        left_char=['(', '{', '[' ]
        right_char=[')','}',']']
        pairs = {')': '(', ']': '[', '}': '{'}
        for each in s:
            if each in left_char:
                stack.append(each)
            elif each in right_char:
                if len(stack)==0:
                    return False
                else:
                    left=stack.pop()
                    if left!=pairs[each]:
                        return False
        return len(stack)==0
                
        