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
        p1 = 0
        p2 = len(nums) - 1
        old_p1 = 0
        old_p2 = len(nums) - 1
        skipped_loop = False
        while p2 - p1 > 2:
            mid = (p2-p1)//2
            if nums[mid] == target:
                return mid
            
            elif nums[mid] > target:
                p2 = mid
                #should always decrease, if not
                #for the loop
                if nums[p2] > nums[old_p2]:
                    #