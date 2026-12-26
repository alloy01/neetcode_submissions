class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]
        cols = [set() for _ in range(9)]
        boxs = [set() for _ in range(9)]

        for r in range(9):
            for c in range(9):
                num = board[r][c]
                box_id = (r // 3) * 3 + (c // 3)

                if num == ".":
                    continue
                
                if (
                    num in rows[r] or
                    num in cols[c] or
                    num in boxs[box_id]
                ):
                    return False
                
                rows[r].add(num)
                cols[c].add(num)
                boxs[box_id].add(num)

        return True