class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = [(position[i], speed[i]) for i in range(len(position))]
        cars = sorted(cars)

        tracker = []
        for i in range(len(cars) - 1, -1, -1):
            if not tracker:
                tracker.append(cars[i])
            else:
                last_car = tracker[-1]
                t1 = (target - last_car[0]) / last_car[1]
                t2 = (target - cars[i][0]) / cars[i][1]
                if (t2 > t1):
                    tracker.append(cars[i])
        
        return len(tracker)