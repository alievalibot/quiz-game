import random
print("Lets start our quize!")
score = 0
total_questions = 7
print("1) Once in how many years does the Europe Championship take place?")
print("1.Every year")
print("2.Once in two years")
print("3.Once in four years")
print("4.Once in five years")
a = int(input("Your answer is:"))
if a == 2:
  print("Correct!")
  score+=1
else:
  print("Wrong(")
  print("The right answer is 2")

print("2) What is 1+1?")
print("1.2")
print("2.11")
print("3.3")
print("4.4")
b = int(input("Your answer is:"))
if b == 1:
  print("Correct!")
  score+=1
else:
  print("Wrong(")
  print("The right answer is 1")

print("3) What sport was removed from the Olympics 2028 but then brought back?")
print("1.Freestyle wrestling")
print("2.Judo")
print("3.Hobbyhorsing")
print("4.Boxing")
c = int(input("Your answer is:"))
if c == 4:
  print("Correct!")
  score+=1
elif c == 3:
  print("Your so funny!")
  print("The right answer is 4")
else:
  print("Wrong(")
  print("The right answer is 4")

print("4) How old is Barack Obama?")
print("1.63")
print("2.74")
print("3.59")
print("4.81")
y = int(input("Your answer is:"))
if y == 1:
 print("Correct!")
 score+=1
else:
 print("Wrong(")
 print("The right answer is 1")

print("5) How many teeth does a horse have?")
print("1.1")
print("2.57")
print("3.36")
print("4.62")
x = int(input("Your answer is:"))
if x == 3:
  print("Correct!")
  score+=1
else:
  print("Wrong(")
  print("The right answer is 3")

print("6) Now based on ur luck u will get a point or.....) ")
j = random.randint(1,100000000000000)
if j == 2:
  print("Lucky bastard")
  score+=1
else:
  print("ur normal guy ")

print("7) ?")
print("1.1")
print("2.57")
print("3.36")
print("4.62")
x = int(input("Your answer is:"))
if x == 3:
  print("Correct!")
  score+=1
else:
  print("Wrong(")
  print("The right answer is 3")

print("Test is over! Your result is:",score/total_questions*100)
