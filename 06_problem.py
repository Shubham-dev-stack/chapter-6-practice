'''Write a program to calculate the grade of a student from his marks from the 
following scheme: 
90 - 100 => Ex 
80 - => A 
70 - 80 => B 
60 - 70  =>C 
50 -  60 => D 
<50        
=> F'''

marks = int (input("enter the marks:"))

if (marks>=90) and (marks<=100):
    print("the grade is ex ")

elif(marks>=80) and (marks<=90):
    print("the grade is A ")

elif(marks>=70) and (marks<=80):
    print("the grade is B ")

elif(marks>=60) and (marks<=70):
    print("the grade is c ")

elif(marks>=50):
    print("the grade is F")


