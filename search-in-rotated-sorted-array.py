class Solution:
    def search(self, nums: list[int], target: int) -> int:
        '''
        first algorithm is finding the smallest element,
        and then doing a binary search with displacement.

        there is probably some way to find the element
        being searched directly, instead of trying to
        find the smallest one, and then using its displacement.

        How would that be done?
        possible situations when looking for target

        nums[p] > target, not looped
        ->we should go the left
        nums[p] < target, not looped
        ->we should gooto the right
        -> but what if our target looped?

        for the looped examples we should just 
        switch both cases when talking about
        looped targets.
        '''
        '''what should we do here?
        
        if the split is on the right side,
        then from p1->target it is completely
        ordered, and in this case
        if target > p1 
        ->then a normal bin_search would do
        if p1 > target then the list was moved
        in a way that moved target to the other side
        
        if the split is on the left side
        ->then all the numbers smaller than nums[mid]
        are from the split until mid
        
        possibilities:
        nums[mid] > target > nums[p1]
        split is here, just continue iterating
        or split is not here, do normal bin search
        
        nums[mid] > target & nums[p1] > target
        split is here, continue iterating HERE
            split is here <=> nums[p1] > nums[mid]
        split is not here, search on the other side
            split is not here <=> nums[mid] > nums[p1]
        
        to clean up, we could check the presence of the
        split immediately after seeing nums[mid] > target
        
        if nums[mid] > nums[p1] <=> split not here
            if target > nums[p1] <=> target in [p1:mid]
                just do a bin search
            if nums[p1] > target <=> target in other side,
                in [split:p2]. Move pointers to there
        
        '''
        p1 = 0
        p2 = len(nums) - 1
        while p2 - p1 > 2:
            mid = (p2-p1)//2
            if nums[mid] == target:
                return mid
            
            elif nums[mid] > target:
                if nums[mid] > nums[p1]: #split on right
                    if target > nums[p1]:
                        p2 = mid #split on right, target [p1:mid]
                    elif nums[p1] > target:
                        p1 = mid #split on right, target [split:p2]
                elif nums[p1] > nums[mid]:
                    p2 = mid #split on left, target [split:mid]
            
            elif target > nums[mid]:
                if nums[p2] > nums[mid]: #split on left
                    if nums[p2] > target:
                        p1 = mid #split on left, target [mid:p2]
                    elif target > nums[p2]:
                        p2 = mid #split on left, target [p1: split]
                elif nums[mid] > nums[p2]: 
                    p1 = mid #split on right, target [mid:split]