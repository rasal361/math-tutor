#import modules
# ask how many questions user wants
#set score start at zero
#loop through number of questions
# create two random numbers and calc answer
# show user the question
# capture answer and modify user score
# output final score 

from random import randrange as r
from time import time as t

no_questions=int(input('How many questions do you want? '))
max_num=int(input('What is the highest number you want to be asked? '))
score=0
answer_list=[]
start=t()
for q in range(no_questions):
    num1 = r(1,max_num+1)
    num2 = r(1,max_num+1)
    ans = num1 * num2
    user_ans = int(input(f'what is {num1} x {num2}?'))
    answer_list.append(f'{num1} X {num2} = {ans} you answered: {user_ans}')
    if user_ans == ans:
        score+=1
    end=t()    
print(f'Thanks for playing, your score is {score} out of {no_questions} {score/no_questions*100:.2f}% correct in {end-start:.2f} seconds ({((end-start)/no_questions):.2f}seconds/question)')        
for a in answer_list:
    print(a)
