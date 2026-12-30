class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adjList = [[] for _ in range(numCourses)]
        for cur, prev in prerequisites:
            adjList[cur].append(prev)

        state = [0] * numCourses

        def dfs(course):
            if state[course] == 1:
                return False

            if state[course] == 2:
                return True

            state[course] = 1
            for next_course in adjList[course]:
                if not dfs(next_course):
                    return False

            state[course] = 2
            return True

        for i in range(numCourses):
            if state[i] == 0 and not dfs(i):
                return False
            
        return True