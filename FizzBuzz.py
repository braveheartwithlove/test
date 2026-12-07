Given an integer n, return a string array answer (1-indexed) where:

answer[i] == "FizzBuzz" if i is divisible by 3 and 5.
answer[i] == "Fizz" if i is divisible by 3.
answer[i] == "Buzz" if i is divisible by 5.
answer[i] == i (as a string) if none of the above conditions are true.
Example 1:

Input: n = 3
Output: ["1","2","Fizz"]
Example 2:

Input: n = 5
Output: ["1","2","Fizz","4","Buzz"]
Example 3:

Input: n = 15
Output: ["1","2","Fizz","4","Buzz","Fizz","7","8","Fizz","Buzz","11","Fizz","13","14","FizzBuzz"]
def fizz_buzz(upper_limit):
    result_sequence = []
    
    for current_number in range(1, upper_limit + 1):
        # Checking both conditions first prevents missing numbers that need the combined word.
        if current_number % 3 == 0 and current_number % 5 == 0:
            result_sequence.append("FizzBuzz")
        elif current_number % 3 == 0:
            result_sequence.append("Fizz")
        # Checking the second condition independently ensures multiples of five are properly labeled.
        elif current_number % 5 == 0:
            result_sequence.append("Buzz")
        else:
            result_sequence.append(str(current_number))
            
    # Returning the fully populated sequence satisfies the output requirement for the caller.
    return result_sequence
    