import csv 

MAX_STUDENTS = 10

schools = []
students = []

school_admissions = []

file = open("HW4_data/HW4_school_prefs_5x50.csv", mode = 'r')
reader = csv.reader(file)

for row in reader:
    row.pop(0)
    array = [int(el) for el in row]
    schools.append(array)
    school_admissions.append([])
    
file = open("HW4_data/HW4_student_prefs_50x5.csv", mode = 'r')
reader = csv.reader(file)

for row in reader:
    row.pop(0)
    array = [int(el) for el in row]
    students.append(array)
    
students_compromise = [0 for s in students]
    
# Returns the least wanted student a given school has admitted
def getLeastWantedStudent(school):
    
    if (len(school_admissions[school]) <= 0):
        return None
    
    preference = schools[school]
    
    # We need to retrieve the ranking of the student
    # the school wants the least, i.e. the maximum ranked 
    
    max_ranking = -1
    least_wanted = None
    
    for student in school_admissions[school]:
        
        if preference.index(student) > max_ranking:
            max_ranking = preference.index(student)
            least_wanted = student
    
    return least_wanted

# Attempt to make a school accept a given student 
# Returns if the school accepted the student 
def admitStudent(school, student):
    
    preference = schools[school]
    
    if len(school_admissions[school]) < MAX_STUDENTS:
        school_admissions[school].append(student)
        return True
    
    least_wanted = getLeastWantedStudent(school)
    lowest_ranking = preference.index(least_wanted)
    student_ranking = preference.index(student)
    
    if (lowest_ranking > student_ranking):
        school_admissions[school].remove(least_wanted)
        print(f"Student {least_wanted} got kicked out from school {school}")
        school_admissions[school].append(student)
        students_compromise[least_wanted]+=1
        return True
    
    students_compromise[student]+=1
    return False
    
# Returns the list of the ids of all men available 
def getFreeStudents():
    
    free_students = [i for i in range (len(students))]
    
    for school_admission in school_admissions:
        
        for student in school_admission:
            
            if student in free_students :
                free_students.remove(student)
    
    return free_students

# Main loop

while len(getFreeStudents()) > 0:
    
    print("Students available:")
    print(getFreeStudents())
    print("Schools current admissions")
    print(school_admissions)
    
    for student in getFreeStudents():
        
        preferred_school = students[student][students_compromise[student]]
        accept = admitStudent(preferred_school, student)  
        
        if (accept):
            print(f"Student {student} got accepted into school {preferred_school}")
        else:
            print(f"Student {student} got rejected from school {preferred_school}")
        
print("Students available:")
print(getFreeStudents())
print("Schools current admissions")
print(school_admissions)

data = []

for i in range(len(schools)):
    
    for student in school_admissions[i]:
        data.append([i,student])
    
with open('HW4_solution.csv', 'w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(["school_id", "student_id"])
    writer.writerows(data)
