class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        courseGraph = {course: [] for course in range(numCourses)}
        for course, preq in prerequisites:
            courseGraph[preq].append(course)

        visited = set()
        visitedOnPath = set()
        result = []

        def dfs(preq):
            print(preq, result)
            if len(courseGraph[preq]) == 0 or preq in visited:
                return True

            if preq in visitedOnPath:
                return False
            else:
                visitedOnPath.add(preq)
            
            for course in courseGraph[preq]:
                if course in visited:
                    continue
                    
                if not dfs(course):
                    return False

                visited.add(course)
                result.append(course)
            
            return True
            
        print(courseGraph)
        for course in range(numCourses):
            print("*******")
            print(result)
            if course not in visited:
                visitedOnPath = set()

                if not dfs(course):
                    return []

                visited.add(course)
                result.append(course)

        return [result[i] for i in range(numCourses - 1, -1, -1)]
