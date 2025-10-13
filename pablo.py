
#a = int(input())
#sum = (a//100 - a//1000 * 10) + (a // 10 - a//100 * 10)
#a = input().split()
# ['4','3','2']
#for i in a:
   # print("*"*int(i))
#a = input()
#s = int(a[2])
#b = int(a[1])
#print(s+b)
#a = input()
#n = input()
#s =n.join(a)
#print(s)
#for i in range (1,100):
 #  print(i)
#s = [1, 2, 3, 4, 5]
#a = sum(s)
#print(a)

#import random
#size = int(input())
#password = []
#for i in range(size):
  # x = random.randint(33,126)
  # char = chr(x)
#password.append(chr(x))
#print(*password,sep ="")
#print("Hi can you guess the number from 1 to 10 :0")
#a = int(input())
#live = 3
#k = 4
#while a!=k:
  # print("Try again lil bro")
  # live-=1

#letter = input()
#a = ""
#alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
#if letter == "Z":
   #print("No more letters")
#else:
  # index = alphabet.index(letter)
  # new_index= index+1
  # a = alphabet[new_index]
  # print(a)
#a = input()
#words = a.split(" ")
#count = len(words)
#print(count)
#a = input().split(".")
#if len(a)<4:
   ## print("NO")
#elif int(a)<=0 or int(a)>=255:
   # print("NO")
#else:
   # print("YES")

#a = input().split()
#lsd = []
#for i in range(len(a)):
 # lsd.append(int(a[i]))
#lsd.sort()
#print(*lsd)
#lsd.sort(reverse=True)
#print(*lsd)
#numbers = [1, 78, 23, -65, 99, 9089, 34, -32, 0, -67, 1, 11, 111]
#sum = 0
#for j in numbers:
    #sum += j**2
#print(sum)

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
  print("no skill just luck")
  score+=1
else:
  print("ur normal guy ")
print("7) Who is K.R.A?")
print("President of Chechnya")
print("Our python teacher")
print("Some no name")
print("My father")
b = int(input("Your answer is:"))
if b == 1:
  print("Correct!")
  score+=1
else:
  print("Wrong(")
  print("The right answer is 1")
print("Test is over! Your result is:",score/total_questions*100)
# test comment

