student={
    'pramod':34,
    'city':'phaltan',
    'college':'viit',
    'course':'mca'
}
list=[]
#1.a
for key in student:
    print(key)
for key,value in student.items():
    print(key,value)
    list.append((key,value))
#b
student['age']=20
print(student)

#c
student.pop("city")
print(student)

#d
student['age']=50
print(student)