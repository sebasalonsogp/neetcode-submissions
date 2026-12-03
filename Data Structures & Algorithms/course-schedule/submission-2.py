class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # BFS Topological Sort type problem. If we detect a cycle it is not possible

        preMap = {i : [] for i in range(numCourses)}

        for pre, crs in prerequisites:
            preMap[crs].append(pre)

        visitSet = set()

        def dfs(crs):
            if crs in visitSet:
                return False
            if preMap[crs] == []:
                return True

            visitSet.add(crs)
            for pre in preMap[crs]:
                if not dfs(pre):
                    return False
            
            visitSet.remove(crs)
            preMap[crs] = []
            return True


        for crs in range(numCourses):
            if not dfs(crs):
                return False

        return True