from collections import deque

class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        ret_candidates = []
        candidates.sort()
        queue = deque()
        queue.append((0, [], 0))
        #total sum, candidates used, next allowed candidate index

        while queue:
            (curr_sum, curr_candidates, next_allowed) = queue.pop()
            if curr_sum == target:
                ret_candidates.append(curr_candidates)
            else:
                i = next_allowed
                while i < len(candidates):
                    to_append_list = []
                    # j = i
                    # iterate on same candidates through j
                    # when you find a new one, flush all lists
                    # then i = j (next different number)
                    j = i
                    curr_append = []
                    while j< len(candidates) and candidates[j] == candidates[i]:
                        curr_append.append(candidates[i])
                        to_append_list.append(curr_append.copy())
                        j += 1
                    for i in to_append_list:
                        new_sum = curr_sum + i[0]*len(i)
                        new_candidates = curr_candidates.copy() + i
                        new_next_allowed = j
                        if new_sum == target:
                            ret_candidates.append(new_candidates)
                        elif new_sum < target:
                            queue.append((new_sum, new_candidates, new_next_allowed))
                    del to_append_list
                    i = j
        return ret_candidates