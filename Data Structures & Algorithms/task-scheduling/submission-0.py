class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = Counter(tasks)
        maxHeap = [-cnt for cnt in counts.values()]
        heapq.heapify(maxHeap)

        q =  deque()
        time=0
        while maxHeap or q:
            time+=1 
            if maxHeap:
                task = heapq.heappop(maxHeap)
                task += 1
                if task:
                    q.append([task, time + n])
            while q and q[0][1] == time:
                heapq.heappush(maxHeap, q.popleft()[0])
        

        return time