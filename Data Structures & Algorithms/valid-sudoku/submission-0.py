from collections import defaultdict

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for _ in range(9)]
        columns = [set() for _ in range(9)]
        boxes = defaultdict(set)

        for i in range(9):
            for j in range(9):

                if board[i][j] == ".":
                    continue

                if board[i][j] in rows[i]:
                    return False
                rows[i].add(board[i][j])

                if board[i][j] in columns[j]:
                    return False
                columns[j].add(board[i][j])

                box_key = (i // 3, j // 3)

                if board[i][j] in boxes[box_key]:
                    return False
                boxes[box_key].add(board[i][j])

        return True