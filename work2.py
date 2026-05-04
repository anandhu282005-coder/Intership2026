2.#list + function
#write a function called grade_it(score) that returns "pass" if the score is greater than 40,;otherwise "fail".then use this function for all marks and in this list

def grade_it(score):
    if score > 40:
        return "pass"
    else:
        return "fail"
marks = [30 , 50 ,70 , 15 , 45 , 35]
for m in marks:
    print(grade_it(m))