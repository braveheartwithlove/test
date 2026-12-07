57. Insert Interval
Medium

You are given an array of non-overlapping intervals intervals where intervals[i] = [starti, endi] represent the start and the end of the ith interval and intervals is sorted in ascending order by starti. You are also given an interval newInterval = [start, end] that represents the start and end of another interval.

Two intervals are considered overlapping if they share at least one point.

Insert newInterval into intervals such that intervals is still sorted in ascending order by starti and intervals still does not have any overlapping intervals (merge overlapping intervals if necessary).

Return intervals after the insertion.

Note that you don't need to modify intervals in-place. You can make a new array and return it.


Example 1:

Input: intervals = [[1,3],[6,9]], newInterval = [2,5]
Output: [[1,5],[6,9]]
Example 2:

Input: intervals = [[1,2],[3,5],[6,7],[8,10],[12,16]], newInterval = [4,8]
Output: [[1,2],[3,10],[12,16]]
Explanation: Because the new interval [4,8] overlaps with [3,5],[6,7],[8,10].


To solve Insert Interval (LeetCode 57) in Python, use a single-pass greedy algorithm that processes the sorted list in three distinct phases.

def insert(intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
    result = []
    i = 0
    n = len(intervals)

    # 1. Add all intervals ending before newInterval starts (no overlap)
    while i < n and intervals[i][1] < newInterval[0]:
        result.append(intervals[i])
        i += 1

    # 2. Merge all overlapping intervals with newInterval
    while i < n and intervals[i][0] <= newInterval[1]:
        newInterval[0] = min(newInterval[0], intervals[i][0])
        newInterval[1] = max(newInterval[1], intervals[i][1])
        i += 1
    result.append(newInterval)

    # 3. Add all remaining intervals starting after newInterval ends
    while i < n:
        result.append(intervals[i])
        i += 1

    return result

How It Works

• Before overlap. Any existing interval whose end time is strictly less than newInterval's start time cannot overlap, so it goes straight into result.
• During overlap. As long as the current interval starts before or when newInterval ends (intervals[i][0] <= newInterval[1]), they share at least one point. Expand newInterval to cover the minimum start and maximum end, then append the merged interval once the loop finishes.
• After overlap. Once an interval starts after newInterval ends, all subsequent intervals are guaranteed not to overlap because the input is already sorted.

Complexity

• Time Complexity: O(n), where n is the number of intervals, since each interval is visited once.
• Space Complexity: O(n) to store the output list (or O(1) auxiliary space excluding the output).

def insert_interval(intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:

    n = len(intervals)
    
    for i in range(n):
        if newInterval[0] < intervals[i][0]:
            intervals.insert(i,newInterval)
            
    if len(intervals) == n:
        intervals.append(newInterval)
            
    result =[]
    
    for interval in intervals:
        if not result or result[-1][1] < interval[0]:
            result.append(interval)
        else:
            result[-1] = [result[-1][0], max(result[-1][1], interval[1])]
    
    return result