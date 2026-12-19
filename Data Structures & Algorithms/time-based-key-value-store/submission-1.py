class TimeMap:

    def __init__(self):
        self.time_map = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.time_map[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        time_based_values = self.time_map[key]
        
        if not time_based_values:
            return ""
        
        l, r = 0, len(time_based_values) - 1
        result_timestamp_index = None
        while (l <= r):
            mid = (l + r) // 2
            if time_based_values[mid][0] == timestamp:
                result_timestamp_index = mid
                break

            if time_based_values[mid][0] > timestamp:
                r = mid - 1
            else:
                result_timestamp_index = mid
                l = mid + 1

        return "" if result_timestamp_index is None else time_based_values[result_timestamp_index][1] 

        