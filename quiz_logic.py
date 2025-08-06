from flashcard_manager import manage_flash1
import random


list_new1=manage_flash1()

random.shuffle(list_new1)
print("hello world")

print(list_new1[1])
user_input=input("please answer the question: \n").strip()

list_p=[]
list_p.append(f"{list_new1[1]}{user_input}")
print(list_p)


list_r=[]
with open("Flashcard.txt", 'r') as f:
                        
            lines= f.readlines()

            for line in lines:
                    line=line.strip()
                
                    ques=line[2:].strip()
                    list_r.append(ques)

                    
                    print(list_r)

for item in list_r:
        if item == list_p[0]:
            print("Your answer is correct! 🎉")
            print(list_p[0])
            break
        else:
                    print("false")
                    break
        