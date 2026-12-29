class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adjList = [[] for _ in range(numCourses)]
        for cur, prev in prerequisites:
            adjList[cur].append(prev)

        visited, path = [0] * numCourses, set()

        def dfs(course):
            if course in path:
                return False
            if visited[course]:
                return True

            visited[course] = 1
            path.add(course)
            for sucr in adjList[course]:
                if not dfs(sucr):
                    return False

            path.remove(course)
            return True

        for i in range(numCourses):
            if visited[i] == 0 and not dfs(i):
                return False
            
        return True