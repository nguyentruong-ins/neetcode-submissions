class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        cars = zip(position, speed)
        cars = sorted(cars)
        car_stack = [cars[-1]]
        
        for i in range(len(cars) - 2, -1, -1):
            nearest_car = car_stack[-1]
            finish_time_1 = (target - nearest_car[0]) / nearest_car[1]
            finish_time_2 = (target - cars[i][0]) / cars[i][1]
            if (finish_time_2 > finish_time_1):
                car_stack.append(cars[i])

        return len(car_stack)