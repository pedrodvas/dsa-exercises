class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        #check cols
        for col in range(len(board)):
            seen_set = set()
            for row in range(len(board[col])):
                cel = board[col][row]
                if cel in seen_set and cel != ".":
                    return False
                seen_set.add(board[col][row])
            print(f"set for curr col={col}:\n {seen_set}")

        #check rows
        for row in range(len(board[0])):
            seen_set = set()
            for col in range(len(board)):
                cel = board[col][row]
                if board[col][row] in seen_set and cel != ".":
                    return False
                seen_set.add(board[col][row])
            print(f"set for curr row={row}:\n {seen_set}")

        #check box
        for ver_box in range(0,3): #each of the boxes
            for hor_box in range(0,3):
                seen_set = set()
                for col in range(0,3):
                    for row in range(0,3):
                        cel = board[col+3*ver_box][row+3*hor_box]
                        if cel in seen_set and cel != ".":
                            return False
                        seen_set.add(board[col+3*ver_box][row+3*hor_box])
                print(f"set for box={ver_box},{hor_box}:\n {seen_set}")
        
        return True