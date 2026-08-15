import numpy as np

arr=np.random.randint(0,101,50)
arr=arr.reshape(10,5)
print(arr)

average=arr.mean()
studentAverage=arr.mean(axis=1)
subjectAverage=arr.mean(axis=0)
highestMark=arr.max()
lowestMark=arr.min()
higheststudentaverage=np.argmax(studentAverage)+1
highestSubjectAverage=np.argmax(subjectAverage)+1
print(studentAverage)
print(subjectAverage)
print(highestMark)
print(lowestMark)
print(higheststudentaverage)
print(highestSubjectAverage)
print(average)

passedStudent=np.all(arr>=40,axis=1)
numberPassed=np.sum(passedStudent)
print(numberPassed)

failedStudent=np.any(arr<40,axis=1)
numberFailed=np.sum(failedStudent)
print(numberFailed)

