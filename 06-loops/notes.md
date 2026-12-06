# Loops in Python

## What is a loop?
A loop repeats a block of code untill the condition is equal to true or all items in a sequence are processed.

```py
#Without loop
print("Hello World")
print("Hello World")
print("Hello World")

#With loop
for i in range(3):
    print("Hello World")
```
## Types of Loops in Python:

- **while loop**
- **for loop**


## The While loop

Syntax:

```py
while condition:
     #the block of code reapets while the condition is True
```

The block of code inside the while will repeat as long as the condition is equla to True. It stops if the condition is False.

```py
count = 0
while count <= 5:
    print(count)  #0,1,2,3,4,5
    count += 1
print("Done")
```

**How does it work?**
- Python checks the condition.
- If it's True, it runs the block, then goes back to step 1.
- If it's False, it skips the block and continues after the loop.

### Infinite Loop
If the condition is always true then the loop runs continuously and it is called infinite loop.

```py
while True:
    print("Hello World")
```

if the condition is false from the start, the loop's body will never run.

```py
x = 10
while x < 5:
    print("Never Prnits")
```

## The For loop
For loop in python has different syntax than in other programming languages.

Syntax:

```py
for item in sequence:
    # code that runs once for each time
```
In Python for loop is used for iterating sequence such as list,dictionary,string,set or tuple.

```py
fruits = ["apple","cherry","coconut"]
for fruit in fruits:
     print(fruit) # apple,cherry,coconut
```

### Iterating String

```py
for l in "Python":
    print(l) # "P","y","t","h","o","n"
```

### Iterating List

```py
numbers = [1,2,3,4,5,6,7]
for n in numbers:
    print(n) #1,2,3,4,5,6,7

for i in range(len(numbers)):
    print(numbers[i]) #1,2,3,4,5,6,7
```

### Iterating Set

```py
for n in (10, 20, 30):
    print(n)
```

### Iterating Dictionary

```py
person = {"name": "Ali", "age": 25}

for key in person:                    # keys by default
    print(key)

for value in person.values():         # values
    print(value)

for key, value in person.items():     # both
    print(key, value)

```

## Break and Continue 
**Break** is used to stop loop completely.

```py
i = 1;
while i < 10:
    if i == 6:
       break
     print(i)
     i += 1

     
for n in range(1,10):
    if n == 5:
       break
    print(n) #1,2,3,4
```
**Continue** is used to skip to the next iteration.

```py
i = 1 
while i < 10:
   i = i + 1
   if i == 5:
        continue:
   print(i)  #1,2,3,4,6,7,8,9
   
 
for n in range(1, 6):
    if n == 3:
        continue
    print(n)
```


## Nested Loops
Sometimes we need to use loop inside another loop.

```py
user = {"name":"Sam","age":25,"country":"Russia","accounts":["Instagram","Facebook","Youtibe","TikTok"]}

for key in user:
    print(key)
    if key == "accounts":
         for account in user["accounts"]:
            print(account)


for i in range(1, 4):
    for j in range(1, 4):
        print(i, j)  #11,12,13,21...33
```

## Range Function in Python
**range()** produces a sequence of numbers to loop over.
|Range | Example |Result |
|-----------|------------|------------| 
|range(stop)|range(5)|0,1,2,3,4|
|range(start, stop)|range(2,6)|2,3,4,5|
|range(start, stop, step)|range(0,10,3)|0,3,6,9|

```py
for i in range(5):
    print(i)             # 0 1 2 3 4

for i in range(1, 6):
    print(i)             # 1 2 3 4 5

for i in range(0, 11, 2):
    print(i)             # 0 2 4 6 8 10

for i in range(5, 0, -1):
    print(i)             # 5 4 3 2 1  (counting down)

number_list = list(range(10))
for number int number_list:
    print(number) #0,1,2,3,4,5,6,7,8,9

```

## else in Loops
An else block after a loop runs only if the loop finished normally, meaning it was not ended by break.
```py
for n in [1,2,3,4,5,6]:
    print(n)
else:
    print("No  numbers")      

i = 0
while i < 10:
    print(i)
else:
    print("Iteration has finished")
```

