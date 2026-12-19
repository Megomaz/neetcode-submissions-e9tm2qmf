class TimeMap:

    def __init__(self):
        self.hashmap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.hashmap.setdefault(key,[]).append((timestamp,value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.hashmap:
            return ""
        
        l,r = 0, len(self.hashmap[key])
        
        while l < r:
            mid = (l+r) // 2
            time,val = self.hashmap[key][mid]

            if time > timestamp:
                r = mid
            else:
                l = mid + 1

        if l == 0:
            return ""

        return self.hashmap[key][l - 1][1]
