class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        nums.sort()
        res = []
        for i in range(n):
            a = nums[i]
            if i > 0 and a == nums[i-1]:
                continue
            l, r = i + 1, n - 1
            while l < r:
                sum = nums[l] + nums[r]
                if sum < -a:
                    l += 1
                elif sum > -a:
                    r -= 1
                else:
                    res.append([a, nums[l], nums[r]])
                    while l < r and nums[l] == nums[l+1]:
                        l += 1
                    while l < r and nums[r] == nums[r-1]:
                        r -= 1
                    l += 1
                    r -= 1
               
        
        return res