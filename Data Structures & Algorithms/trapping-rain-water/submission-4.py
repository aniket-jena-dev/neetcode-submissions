class Solution:
    def trap(self, height: List[int]) -> int:
        n = len(height)
        a = []
        pre = 0
        for i in range(n):
            pre = max(pre, height[i])
            a.append(pre)
        
        b = [0]*n
        post = 0
        for i in range(n - 1, -1, -1):
            post = max(post, height[i])
            b[i] = post
        
        res = 0
        for i in range(n):
            water = min(a[i], b[i]) - height[i]
            if water < 0:
                water = 0
            res += water
        
        return res