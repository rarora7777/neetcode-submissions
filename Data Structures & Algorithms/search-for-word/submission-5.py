class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        R = len(board)
        C = len(board[0])

        cur_path = set()

        N = len(word)

        def dfs(root, i):
            # print(root, i)
            if i == N-1:
                return True
            
            cur_path.add(root)
            r, c = root
            for (r1, c1) in [(r-1, c), (r+1, c), (r, c-1), (r, c+1)]:
                if r1<0 or c1<0 or r1>=R or c1>=C:
                    continue
                elif board[r1][c1] != word[i+1] or (r1, c1) in cur_path:
                    continue
                
                # cur_path.add((r1, c1))
                if dfs((r1, c1), i+1):
                    return True
            
            cur_path.remove(root)
            return False
        
        for r in range(R):
            for c in range(C):
                if board[r][c] == word[0]:
                    if dfs((r, c), 0): return True
        
        return False
            



        