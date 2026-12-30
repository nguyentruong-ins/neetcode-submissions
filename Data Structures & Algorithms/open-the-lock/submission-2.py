class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        if '0000' in deadends:
            return -1 
        
        def children(lock):
            res = []
            for i in range(4):
                l1 = list(lock)
                l1[i] = str((int(l1[i]) + 1) % 10)
                res.append("".join(l1))

                l2 = list(lock)
                l2[i] = str((int(l2[i]) - 1 + 10) % 10)
                res.append("".join(l2))
            return res
        
        q = deque([("0000", 0)])
        visit = set(deadends)

        while q:
            lock, turns = q.popleft()
            if lock == target:
                return turns
            for child in children(lock):
                if child not in visit:
                    visit.add(child)
                    q.append((child, turns + 1))
        
        return -1