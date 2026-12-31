class Solution:
    def isValidSudoku(self, board: list[list[str]]) -> bool:
        #check cols
        for col in range(len(board)):
            seen_set = set()
            for row in range(len(board[col])):
                cel = board[col][row]
                if cel != "." and cel in seen_set:
                    return False
                seen_set.add(board[col][row])

        #check rows
        for row in range(len(board[0])):
            seen_set = set()
            for col in range(len(board)):
                cel = board[col][row]
                if cel != "." and board[col][row] in seen_set:
                    return False
                seen_set.add(board[col][row])

        #check box
        for ver_box in range(0,3): #each of the boxes
            for hor_box in range(0,3):
                seen_set = set()
                for col in range(0,3):
                    for row in range(0,3):
                        cel = board[col+3*ver_box][row+3*hor_box]
                        if cel != "." and cel in seen_set:
                            return False
                        seen_set.add(board[col+3*ver_box][row+3*hor_box])
        
        return True