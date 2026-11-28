# Input: intervals = [[1,3],[2,6],[8,10],[15,18]]  
# Output: [[1,6],[8,10],[15,18]]

# Input: intervals = [[1,4],[4,5]]  
# Output: [[1,5]]

def merge(intervals: list[list[int]]) -> list[list[int]]:
    res = []
    intervals.sort(key=lambda x: x[0])
    for inter in intervals:
        if not res:
            res.append(inter)

        