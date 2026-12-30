class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adjList = defaultdict(list)
        for next_course, prev_course in prerequisites:
            adjList[prev_course].append(next_course)
        
        visited, path = set(), set()
        topoSort = []

        def dfs(course):
            if course in path:
                return False

            if course in visited:
                return True

            visited.add(course)
            path.add(course)

            for next_course in adjList[course]:
                if not dfs(next_course):
                    return False

            topoSort.append(course)
            path.remove(course)

            return True

        for course in range(numCourses):
            if course not in visited:
                if not dfs(course):
                    return []

        return topoSort[::-1]