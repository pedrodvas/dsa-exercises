from collections import deque

class Solution:
    def generateParenthesis(self, n: int) -> list[str]:
        '''
        idea: write a bfs that creates new combinations
        of parenthesis and returns when we reach our n.

        let's check how the recursion will be built:

        we are going to have something like

        S -> ()S | (S) | S()

        duplicates are a problem when our S is (), for
        example. To fix that, I will also use a set that
        watches over that.

        the above solution was wrong.
        The correct one is creating the string in a greedy way,
        as long as no right parenthesis are used before a left one.
        '''

        max_string_size = 2*n
        starting_combination = ("", n, n) #string and its parenthesis left to use
        bfs_queue = deque()
        bfs_queue.append(starting_combination)
        return_list = []

        while bfs_queue:
            (string, counter_left, counter_right) = bfs_queue.popleft()
            if len(string) == max_string_size:
                return_list.append(string)
            else:
                if counter_left > 0:
                    new = (string+"(", counter_left-1, counter_right)
                    bfs_queue.append(new)
                if counter_right > 0 and counter_left < counter_right:
                    new = (string+")", counter_left, counter_right-1)
                    bfs_queue.append(new)

        return return_list

if __name__ == "__main__":
    s = Solution()
    s.generateParenthesis(n=3)