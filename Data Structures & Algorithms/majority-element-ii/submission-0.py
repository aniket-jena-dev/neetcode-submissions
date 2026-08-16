class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        n = len(nums)

        can1 = can2 = None
        c1 = c2 = 0

        for v in nums:
            if v == can1:
                c1 += 1
            elif v == can2:
                c2 += 1
            elif c1 == 0:
                c1 = 1
                can1 = v
            elif c2 == 0:
                c2 = 1
                can2 = v
            else:
                c1 -= 1
                c2 -= 1
        
        c1 = c2 = 0
        for v in nums:
            if v == can1:
                c1 += 1
            elif v == can2:
                c2 += 1
        
        res = []
        if c1 > (n//3):
            res.append(can1)
        
        if c2 > (n//3):
            res.append(can2)
        
        return res
            
