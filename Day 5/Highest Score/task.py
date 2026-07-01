student_scores = [150, 142, 185, 120, 171, 184, 149, 24, 59, 68, 199, 78, 65, 89, 86, 55, 91, 64, 89]
print(range(1, 10))

high_score = 0

for score in student_scores:
    if score > high_score:
        high_score = score

print(high_score)

practice_numbers = [8, 65, 89, 86, 55, 91, 64, 89]

high_score2 = 0

for score2 in practice_numbers:
    if score2 > high_score2:
        high_score2 = score2

print(high_score2)