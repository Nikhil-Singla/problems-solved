class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        ret = 0
        for i in range(n):
            subs = [nums[i], nums[i]]       # [min, max]
            
            for j in range(i+1, n):
                subs[0] = (nums[j] if nums[j] < subs[0] else subs[0])
                subs[1] = (nums[j] if nums[j] > subs[1] else subs[1])

                ret += subs[1] - subs[0]    # always >= 0

        return ret
