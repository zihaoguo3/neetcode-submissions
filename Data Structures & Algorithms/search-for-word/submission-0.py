class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        visited = set()                      # cells on the current path

        def dfs(r, c, i):
            # 1. all letters matched?
            if i==len(word):
                return True

            # 2. off the board? (4 cases)
            if r>=rows or r<0 or c>=cols or c<0:
                return False

            # 3. already used, or wrong letter?
            if (r,c) in visited or board[r][c]!=word[i]:
                return False

            # 4. this cell matches: mark it
            visited.add((r, c))

            # 5. try all 4 directions
            found = (
                dfs(r+1, c, i+1) or     # up
                dfs(r-1, c, i+1) or     # down
                dfs(r, c+1, i+1) or     # left
                dfs(r, c-1, i+1)        # right
            )

            # 6. backtrack: unmark it
            visited.discard((r, c))

            return found

        # try every cell as the start
        for r in range(rows):
            for c in range(cols):
                if dfs(r, c, 0):
                    return True

        return False
