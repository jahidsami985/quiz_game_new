def manage_flash1():

    print("hello sami")
    list_q=[]
    with open("Flashcard.txt", 'r') as f:
                    
        lines= f.readlines()

        for line in lines:
            line=line.strip()
            if line.startswith("Q:"):
                ques=line[2:].strip()
                list_q.append(ques)

            
                print(list_q)

    return list_q



manage_flash1()
list_new=manage_flash1()
print("hello")
