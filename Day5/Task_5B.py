student_score = [123,234,178,199,82,61]
print("Using sum method : "+ str(sum(student_score)))
print("Using max method : "+ str(max(student_score)))
print("Using min method : "+ str(min(student_score)))

sum = 0
for score in student_score:
    sum = sum + score

print(sum)

highest_score = 0
for score in student_score:
    if score > highest_score:
        highest_score = score
print(highest_score)

lowest_score = student_score[0]
for score in student_score:
    if score < lowest_score:
        lowest_score = score
print(lowest_score)