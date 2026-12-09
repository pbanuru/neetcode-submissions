class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxes = [[set() for _ in range(3)] for _ in range(3)]

        for r in range(9):
            for c in range(9):
                e = board[r][c]
                if e == '.':
                    continue

                sets = [rows[r], cols[c], boxes[r//3][c//3]]
                for s in sets:
                    if e in s:
                        return False
                    s.add(e)
        
        return True

                