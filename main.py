import numpy as np

np.random.seed(42)

marks=np.random.randint(0,100,size=(100,5))
print(marks)
student_avg=np.mean(marks,axis=1)
print(student_avg)
subject_avg=np.mean(marks,axis=0)
print(subject_avg)
topper_person=np.argmax(student_avg)
print(topper_person)

#statistics
subject_std = np.std(marks,axis=0)
print(subject_std)

student_std=np.std(marks,axis=1)
print(student_std)

subject_var=np.var(marks,axis=0)
print(subject_var)

student_var=np.var(marks,axis=1)
print(student_var)

percentile_90 = np.percentile(marks,80)
print(percentile_90)

rankings=np.argsort(student_avg)
print(rankings)

top5students = rankings[:5]
print(top5students)

min_value=marks.min(axis=0)
max_value=marks.max(axis=0)
normalizing = (marks-min_value)/(max_value-min_value)
print(normalizing)

fail_score=np.any(marks<35,axis=1)
print(fail_score)

weights =np.array([0.2,0.2,0.2,0.2,0.2])

final_scores=np.dot(marks,weights)
print(final_scores)