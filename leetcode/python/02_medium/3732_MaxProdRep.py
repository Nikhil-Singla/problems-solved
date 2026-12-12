class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort(key=lambda x: abs(x), reverse=True)

        triplet = nums[0:3]
        firsthalf = triplet[0] * triplet[1]

        return abs(firsthalf) * 10**5
