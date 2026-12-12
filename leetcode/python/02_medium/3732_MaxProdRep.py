class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort(key=lambda x: abs(x), reverse=True)

        triplet = nums[0:3]
        firsthalf = triplet[0] * triplet[1]

        if firsthalf > 0:
            return firsthalf * 10**5
        else:
            return firsthalf * 10**5 * -1
