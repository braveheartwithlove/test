class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        max_candies = max(candies)
        return [candy + extraCandies >= max_candies for candy in candies]

class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        max_candies = max(candies)
        ans=[]
        for candy in candies:
            if candy + extraCandies >= max_candies:
                sol = True
            else sol =False
            ans.append(sol)
        return ans
            
• Find the current max: max_candies = max(candies) finds the highest candy count any kid already has.
• Compare each kid: For every kid's candy count, adding extraCandies and checking >= max_candies tells you if they tie for or beat the current maximum (True or False).
• Complexity: \(O(n)\) time to scan the list twice (once for max(), once for the comprehension) and \(O(n)\) space for the returned boolean list.
