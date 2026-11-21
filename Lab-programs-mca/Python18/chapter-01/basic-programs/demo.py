students = [
    {"name": "Aarav", "marks": {"English": 78, "Maths": 85, "Science": 91}},
    {"name": "Priya", "marks": {"English": 88, "Maths": 92, "Science": 84}},
    {"name": "Rohan", "marks": {"English": 70, "Maths": 75, "Science": 80}}
]

for student in students:
    name = student["name"]
    marks_dict = student["marks"]
    
    # Extract only the numeric marks
    marks_list = list(marks_dict.values())
    
    # Calculate the average
    average = sum(marks_list) / len(marks_list)
    
    print(f"{name}'s Marks: {marks_list} | Average: {average:.2f}")
