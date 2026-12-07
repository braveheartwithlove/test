
1. Greedy Value-Symbol Pairs (AlgoMap.io Solution)

This is the standard, concise greedy approach featured on AlgoMap.io, which maps both standard and subtractive values (900, 400, 90, 40, 9, 4) in descending order.

class Solution:
    def intToRoman(self, num: int) -> str:
        vals = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
        syms = ["M", "CM", "D", "CD", "C", "XC", "L", "XL", "X", "IX", "V", "IV", "I"]
        
        roman = []
        for i in range(len(vals)):
            while num >= vals[i]:
                roman.append(syms[i])
                num -= vals[i]
                
        return "".join(roman)