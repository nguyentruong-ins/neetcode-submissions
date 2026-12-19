class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        """
            In order to find the minimum number of CPU, we will need to always choose the task that can be done ASAP

            What can be the sorted value?
                - the next cycle the task can be processed 
                    -> how can we know which task is still not be processed 
                        -> we can use a map to know the number of remaining jobs -> if a job count is 0 -> we can remove from the q
                - How many cycles can the task be processed -> we will need to update the remaining cycle of the remaing tasks -> which looks a bit heavy?
        """
        cycle = 1
        task_map = {}
        task_q = []

        for task in tasks:
            if task not in task_map:
                task_map[task] = 1  
                task_q.append((0, task))
            else:
                task_map[task] = task_map[task] + 1
        
        while task_q:
            print("Heap:", task_q)
            print("Cycle:", cycle )
            next_cycle, task = heapq.heappop(task_q)

            if cycle > next_cycle:  
                if task in task_map and task_map[task] != 0:
                    task_map[task] = task_map[task] - 1

                    if task_map[task] != 0:
                        heapq.heappush(task_q, (next_cycle + 1 + n, task))
            else:
                heapq.heappush(task_q, (next_cycle, task))
            
            cycle += 1

        return cycle - 1
