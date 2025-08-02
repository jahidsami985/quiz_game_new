print("Hello! Are you ready for the quiz?\n")
print("Please answer the following quiz:\n")


def questions_ans():

            with open("quiz.txt", 'r') as f:
                content = f.read().strip()

            # Split by empty lines between questions
            questions = content.split('\n\n')


        

            for question in questions:
                print(question)
                ans = input("Your answer (A/B/C/D): ")
                

    # Save to file
            with open("user_quiz_ans.txt", "w") as file:
                for item in answers:
                    file.write(item + "\n")
                    
                    
questions_ans()