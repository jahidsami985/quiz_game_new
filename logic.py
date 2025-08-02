

with open("quiz_ans.txt", 'r') as f1,  open("user_quiz_ans.txt",'r') as f2:
        ans1 = f1.read().strip()
        ans2=f2.read().strip()
        print(ans1)
        print(ans2)
      
        score = 0
        for correct, user in zip(ans1, ans2):
            if correct == user:
                score += 1

        print(f"Your Score: {score}/{len(ans1)}")
