class TimeMap:

    def __init__(self):
        self.hMap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.hMap:
            self.hMap[key] = []

        self.hMap[key].append((value, timestamp))
        
    def get(self, key: str, timestamp: int) -> str:
        values = self.hMap.get(key, [])
        n = len(values)
        l,r = 0, n-1
        best = None

        while l <= r:
            mid = (l+r)//2

            if values[mid][1] == timestamp:
                return values[mid][0]
            elif values[mid][1] < timestamp:
                best = mid
                l = mid + 1 
            else:
                r = mid - 1

        if best == None:
            return ""
        return values[best][0] 
        
        


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)