# import asyncio
# import math

# async def waitFor(x):
#     await asyncio.sleep(x)
#     print(x)

# async def sortArray(array):
#     tasks = [asyncio.create_task(waitFor(number)) for number in array]
#     await asyncio.gather(*tasks)

# array = [4,6,2,3,8,7,1,5,10,9]

# # asyncio.run(sortArray(array))

# # print(array.sort())
# # print(array, "\n", array.sort(), "\n", array)

# # for num in range(1,101) :
# #     if num % 3 == 0 and num % 5 == 0 :
# #         print("FizzBuzz")
# #     elif num % 3 == 0 :
# #         print("Fizz")
# #     elif num % 5 == 0 :
# #         print("Buzz")
# #     else :
# #         print(num)

# # def isPrime(number) :
# #     for num in range(2, round(math.sqrt(number) + 1)) :
# #         if number % num == 0 :
# #             return False
# #     return True

# # for number in range(3, 10000001) :
# #     print(number, isPrime(number))

# salary = int(input())

# print(True if salary >= 30000 and salary < 250000 else False)


# # print(math.sqrt(3))
# # print(3 ** 0.5)
# # print(3 % 1.7320508075688772)

# percentage = 100
# year = 0

# while percentage > 1 :
#     year += 30
#     percentage *= 0.5

# print(year)

# n = int(input("Enter an Integer: "))
# i = abs(n)

# while i != 0 :
#     print(i % 10)
#     i = i // 10

# if n < 0 :
# #     print("-")

# total = 0
# print("Enter Values, 0 to quit: ")

# sentinel = 1

# while sentinel != 0 :
#     sentinel = int(input())
#     total += sentinel
# print("Sum: ", total)

# from math import sqrt

# n = int(input("Enter a positive integer: "))

# print("  n | Root of n")
# print("----|----------")

# for i in range(0, n + 1) :
#     print(" ", i, "| ", "%.6f" %(sqrt(i)))
   
# j = 4
# while j > 0 : 
#     k = 1
#     while j >= k :
#         print("#", end="")
#         k = k + 1    
#     print()
#     j = j - 1



# n = int(input("Enter value of n: "))

# # Draw top half and middle of the triangle
# # n == 3
# for leftStars in range(n) : 
#    for column in range(2 * n - 1) :
#       firstStar = n - 1 - leftStars
#       lastStar = n - 1 + leftStars

#       if column < firstStar or column > lastStar :
#          print("-", end="")
#       else :
#          print("*", end="")

#    print()
# # Draw bottom half of the triangle
# for leftStars in range(n - 2, -1, -1) :
#     firstStar = n - 1 - leftStars
#     lastStar = n - 1 + leftStars

#     for column in range(2 * n - 1) :
#         if column < firstStar or column > lastStar :
#             print("-", end="")
#         else :
#             print("*", end="")
#     print()

# word = input("word: ")
# position = len(word) - 1  # Start from the last character
# found = False

# while position >= 0:  # Iterate backward through the string
#     ch = word[position]
#     if ch.isupper():
#         found = True
#         break  # Stop once the last capital letter is found
#     position -= 1  # Move to the previous character

# # If no capital letter was found, set position to -1
# if not found:
#     position = -1

# print("Position:", position)

# Show how a while loop, with use of a Boolean variable in its condition, can be used to implement prompting user until a valid value is entered for salary. Use salary greater or equal to $30,000 and less than $250,000 as a valid range for salary
# Can you always replace a for loop with an equivalent while loop? If yes, explain how. Otherwise, explain why it is not possible.

# values = [0]
# for element in values :
#     if 30000 <= values[-1] < 250000 :
#         print("Salary: ", values[-1])
#     else :
#         number = int(input("Please enter a salary greater than or equal to $30,000 and less than $250,000: "))
#         values.append(number)

# validValue = False

# while validValue == False :
#     for number in [29999, 250000, 50000] :
#         print(f"Please enter a salary greater than, or equal to, $30,000, and less than $250,000: {number}")
#         salary = number
#         if 30000 <= salary < 250000 :
#             validValue = True
#             print("Salary: ", salary)

# i = 0 
# total = 0
# while total > -10 :
#     i = i + 1
#     total = total - 1
#     print(i, total)

# def factorialize(number) :
#     factorial = number
#     for n in range(number - 1, 1, -1) :
#         factorial *= n
#     return factorial


# for n in range(1, 11) :
#     print(factorialize(n))


##
#   Returns a string of asterisks of the same length as 
#   a given string.
#   @param string a string such as "secret"
#   @return a string with each character of str changed to a *, such as 
#   "******".
#
# def hideCharacters(string) :
#    return ["*" * len(string)]

# print(hideCharacters("hello"))
# def countSpaces(string) :
#     spaces = 0
#     for char in string :
#         if char == " " :
#             spaces += 1
#     return spaces

# def main() :
#    userInput = input("Enter a string: ")
#    print(countSpaces(userInput))
   
# main()


# def sayAGreeting(name) :
#     print("Hello, ", name)

# name = input("What is your name? ")
# sayAGreeting(name)

# def numberToWord(number) :
#     workingValue = number
#     ones = workingValue % 10

# num = int(input("Enter an integer: "))

# def evenOdd(n) :
#    if n % 2 == 0 :
#       return "even"
#    return "odd"

# print("The integer is", evenOdd(num))

# def function(param) :
#     variable = param

# print(function("thing"))


# def mysteriousFunction1(i) :
#    n = 0
#    while n * n <= i :
#         n += 1
#         print(n)
#    return n - 1

# b = 0
# for n in range(20) :
#     i = mysteriousFunction1(n)
#     b += 1

# # print(b)

# mystery(10, 2)
# def mystery(num1, num2) :
#    result = num1 ** num2
#    return result 

line = "to be or not to be"
wordlist = line.split()
print(wordlist)