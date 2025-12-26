import numpy as np
dt=[('name','S15'),('class',int),('height',float)]
students_details=[('james',5,48.5),('nail',6,52.5),('paul',5.42.10),('pit',5,40.11)]
students=np.array(students_details,dtype=dt)
print("original array:")
print(students)
print("sort by heigth")
print(np.sort(students,order='height'))