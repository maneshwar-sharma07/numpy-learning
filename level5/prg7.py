import numpy as np

marks=np.array([
    [80,75,90],
    [60,85,70],
    [95,90,88]
])

# n=len(marks[0])
# highestAvg=0
# highestScorer=0
# for i in range(0,len(marks)):
 #   totalSum=marks[i:i+1,0:n].sum()
 #   average=totalSum/n
  #  print(f"the average marks of student {i+1} is {average}")
  #  if highestAverage<average:
   #     highestAverage=average
   #     highestScorer=i+1
    

# subjectTotal=marks.sum[axis=0]

# for i in range(0,len(subjectTotal)):
 #   average= subjectTotal[i]/len(marks)
 #   print(f"the average marks of each subject {i+1} is: {average}")

# maximumMark=marks.max()
# print(maximumMark)

# print(highestScorer)

# the above code can be written in short like:

average=marks.mean(axis=1)
subjectAverage=marks.mean(axis=0)
highestScorer=np.argmax(subjectAverage)+1
maximumMark=marks.max()

print(average)
print(subjectAverage)
print(highestScorer)
print(maximumMark)



    