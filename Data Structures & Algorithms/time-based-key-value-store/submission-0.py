class TimeMap:

    def __init__(self):
        self.hm = {}
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.hm:
            self.hm[key] = []

        self.hm[key].append((value, timestamp))
        

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.hm:
            return ""

        arr = self.hm[key]

        l, r = 0, len(arr)-1
        ans = ""
        while l <= r:
            mid = l + (r-l)//2
            if arr[mid][1] <= timestamp:
                ans = arr[mid][0]
                l = mid+1
            else:
                r = mid-1        
        return ans
        


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)