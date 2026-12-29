class TimeMap:

    def __init__(self):
        self.base = dict()

    def set(self, key: str, value: str, timestamp: int) -> None:
        specific = self.base.get(key, dict())
        specific[timestamp] = value
        self.base[key] = specific
        return

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.base:
            return ""
        t = timestamp
        while t >= 0:
            if t in self.base[key]:
                return self.base[key][t]
            t = t - 1
        return ""