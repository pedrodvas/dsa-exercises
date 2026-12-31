from collections import deque

class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        '''
        idea is using a search with sum to look for
        the target. In order to prevent repetitions
        when calculating the current sum, I will
        allow only non-decreasing steps to be added
        to each current sum. This will be done using
        a BFS adding tuples with our list, being
        ()
        '''
        candidates.sort()

        ret_candidates_list = []
        
        queue = deque()
        queue.appendleft((0, [], 0)) #sum, list used, index of next available digit

        while queue:
            (total_sum, candidates_used, index) = queue.popleft()

            i = index
            while i < len(candidates):
                new_sum = total_sum + candidates[i]
                if new_sum > target:
                    break
                new_candidates_used = candidates_used.copy()
                new_candidates_used.append(candidates[i])
                if new_sum == target:
                    ret_candidates_list.append(new_candidates_used)
                else: #new_sum < target
                    add = (new_sum, new_candidates_used, i)
                    queue.append(add)
                i += 1

        return ret_candidates_list            