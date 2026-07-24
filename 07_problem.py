# Write a program to find out whether a given post is talking about “shubham” or not.

post = input("enter the post:")

if ("shubham ".lower() in post.lower() ):
    print("given post is talking about shubham ")
else :
    print("given statement is not talkinga about shubham")