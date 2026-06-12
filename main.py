from statistics import mean as m
admins = {'abbas': 'abbas@123','imam':'imam@123'}
studentDict ={'abc':[78,87,99],
               'xyz':[67,87,88],
               'mno':[98,89,77]}
def enterGrades():
    nameToEnter = input ('Student Name:')
    gradeToEnter = input ('Grade:')

    if nameToEnter in studentDict:
        print('adding grade....')
        studentDict[nameToEnter].append(gradeToEnter)
    else:
        print("student name doestnot exist")   
    print(studentDict)     
def removeStudent():
    nameToEnter = input ("what student to remove : ")
    if nameToEnter in studentDict:
        print('removing student...')
        del studentDict[nameToEnter]
    print(studentDict)
def studentAVGs():
    for eachStudent in studentDict:
        gradeList = studentDict[eachStudent]
        avgGrade =m(gradeList)    
        print(eachStudent,"has a average grade:",avgGrade)
def main():
    print("""
    Welcome to school grade 
    [1] = enter grade
    [2] = remove grade
    [3] = student average
    [4] = exit   
    """)
    action = input ("what would you like to do today?(enter a number)")

    if action == "1":
        enterGrades()
    elif action =="2":
        removeStudent()
    elif action == "3":
        studentAVGs()
    elif action =="4":
        exit()    
    else:
        print("ivalid number try again")
login = input ("username: " )
passw = input ("password: ")
 
if login in admins:
    if admins[login] == passw:
        print("welcome",login)
        while True:                   
           main()
    else:
        print("invalid password,please try again")
else:
    print("invlaid user name, report the error")               
