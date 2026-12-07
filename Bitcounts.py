def count_set_bits(n: int) -> int:
    count = 0
    while n > 0:
        n &= (n - 1)
        count += 1
    return count

print(count_set_bits(13))  # Output: 3
n = 13 &12  1101 1100 =1100    1

1100 1011 = 1000 2

count =3
1000 0111 =0

If you are solving a coding problem (like LeetCode 191) where built-in helpers aren't allowed, use Brian Kernighan's algorithm. The expression n & (n - 1) clears the lowest set bit in each iteration, running in O(k) time where k is the number of
