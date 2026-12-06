#Count to 10: Use a for loop with range() to print the numbers from 1 to 10.
#Then use a while loop to do the same thing.
for num in range(1,11):
    print(num)

count = 1
while count <= 10:
    print(count)
    count += 1

#Countdown: Print the numbers from 10 down to 1, Use range() with a negative step.
print("--------------------------------------")
count1 = 10
while count1 >= 1:
    print(count1)
    count1 -= 1

for n in range(10,0,-1):
    print(n)

#Even numbers: Print all even numbers from 2 to 50 in two different ways:
#once with range(start, stop, step), and once with range(1, 51) and an if using %.
print("--------------------------------------")
for even_num in range(0,51,2):
    print(even_num)

for even_num in range(1,51):
    if even_num % 2 == 0:
        print(even_num)

#Multiplication table:
#Ask the user for a number and print its multiplication table from 1 to 10 in the format 7 x 3 = 21.
print("--------------------------------------")
mul_number = int(input("Enter multiplication number from 1 to 10: "))
if mul_number > 0 and 11 > mul_number:
    for n in range(1,11):
        print(f"{mul_number} * {n} = {mul_number * n}")
else:
    print("Invalid input")

#Loop over a string: Create text = "Programming is fun".
#Use a loop to count how many vowels it contains (a, e, i, o, u, in any case). Print the count.
#Then print each character on its own line, skipping the spaces (use continue).
print("--------------------------------------")
text = "Programming is fun"
count_vowels = 0
for l in text:
    if l.lower() in "aeoieu":
        count_vowels += 1
    if l == " ":
        continue
    print(l)
print(count_vowels)

#Find the maximum and minimum: Create numbers = [14, 7, 92, 3, 58, 41].
#Using a loop and without max() or min(), find and print the largest and smallest numbers.
#Then check your answers with max() and min().
print("--------------------------------------")
numbers = [14, 7, 92, 3, 58, 41]
biggest = numbers[0]
smallest = numbers[0]
for n in numbers:
   if n > biggest:
       biggest = n
   if n < smallest:
       smallest = n
print(biggest, smallest, max(numbers),min(numbers))

#Factorial: Ask the user for a number and calculate its factorial with a loop (5! = 5 x 4 x 3 x 2 x 1 = 120).
#Print "No factorial for negative numbers" if the input is below 0. Test with 0 (the answer is 1), 5, and 10.
print("--------------------------------------")
fact = int(input("Enter factorial number: "))
fact_result = 1
if fact == 0:
    fact_result = 1
elif fact > 0:
    print("Hello")
    for n in range(1,fact + 1):
        fact_result *= n
else:
    print("Ivalid input")
print(f"{fact}!= {fact_result}")

#Password validation with while: Keep asking the user for a password until they type the correct one ("python123").
# Count the attempts. After 3 wrong attempts, use break to stop and print "Account locked".
# If they get it right, print "Welcome" and the number of attempts used.
passwd = input("Enter your password: ")
passwd_count = 1
while True:
    if passwd == "python123":
        print("Welcome")
        break
    elif passwd != "python123" and passwd_count != 3:
        passwd = input("Enter your password: ")
    elif passwd_count == 3:
        print("Account locked")
        break
    passwd_count += 1

passwd1 = "python123"
paswd_count2 = 0
while paswd_count2 < 3:
    user_passwd = input("Enter your password: ")
    if user_passwd == passwd1:
        print("Welcome")
        print("Attempts: ",paswd_count2)
        break
    paswd_count2 += 1
else:
    print("Account locked")

#Patterns with nested loops: Print patterns for n = 5, using
#nested loops (with end="" and an empty print() to move to the next line):
"""
*
**
***
****
*****

1
12
123
1234
12345
"""
star_num = int(input("Enter star's number: "))
for row in range(1,star_num+1):
    for _ in range(row):
        print("*",end="")
    print()

for row in range(1,6):
    for col in range(1,row + 1):
        print(col,end="")
    print()