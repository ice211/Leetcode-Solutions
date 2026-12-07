class TimeMap:

    def __init__(self):
        self.hMap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.hMap:
            self.hMap[key] = []
        
        self.hMap[key].append((value, timestamp))


    def get(self, key: str, timestamp: int) -> str:
        if key not in self.hMap:
            return ""
        
        timeList = self.hMap[key]
        l = 0
        r = len(self.hMap[key]) - 1 
        best = -1 

        while l <= r:
            mid = (l + r) // 2
            
            if timeList[mid][1] == timestamp:
                return timeList[mid][0]

            elif timeList[mid][1] < timestamp:
                best = mid
                l = mid + 1

            else:
                r = mid - 1

        if best == -1:
            return ""

        return timeList[best][0]

# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)