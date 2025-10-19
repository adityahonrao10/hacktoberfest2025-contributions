class Solution:
    def exist(self, board, word):
        def backtrack(i, j, index):
            if index == len(word):
                return True
            if i < 0 or i >= len(board) or j < 0 or j >= len(board[0]) or board[i][j] != word[index]:
                return False
            
            temp, board[i][j] = board[i][j], '/'
            result = (backtrack(i + 1, j, index + 1) or
                      backtrack(i - 1, j, index + 1) or
                      backtrack(i, j + 1, index + 1) or
                      backtrack(i, j - 1, index + 1))
            board[i][j] = temp
            return result
        
        for i in range(len(board)):
            for j in range(len(board[0])):
                if backtrack(i, j, 0):
                    return True
        return False
