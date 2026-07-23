import mysql.connector as ms

# Database connection
def connect_db(): 
    #change host,user,password and databse according to you!
    db=ms.connect(
    host="127.0.0.1",
    user="root",
    password="",
    database="student_management"
    )
    return db
    

 

#to add student
def add_student():

    name = input("Enter student name: ")
    roll_no = int(input("Enter roll number: "))
    mobile_no = int(input("Enter mobile number: "))
    Class=input("Enter student class :")
    house=input('Enter house :')
    address=input("Enter address :")
    db=connect_db()
    cursor =db.cursor()
    cursor.execute(
        "select * from student where name = %s And roll_no = %s",
        (name,roll_no)

    )
    student=cursor.fetchone()
    if not student:
        query = """
        INSERT INTO student (name, roll_no, mobile_no, Class, house, address)
        VALUES (%s, %s, %s,%s, %s,%s)
        """

        values = (name, roll_no, mobile_no,Class,house, address)

        cursor.execute(query, values)

        db.commit()
        cursor.close()
        db.close()
        print("Student added successfully!")
    else:
        print("student already present!")

    
# to delete student 
def del_student():
  
    name = input("Enter student name: ")
    roll_no = int(input("Enter roll number: "))
    
    db = connect_db()
    cursor=db.cursor()
    cursor.execute(
        "select * from student where name = %s And roll_no = %s",
        (name,roll_no)

    )
    student=cursor.fetchone()

    if not student:
        print("Student not present")
    else:
        cursor.execute("DELETE FROM student where roll_no=%s and name=%s",
        (roll_no,name)
        )
        print("Student entity deleted!")
    db.commit()  
    cursor.close()
    db.close()  



#to show student info

def show_student_info():
    name = input("Enter student name: ")
    roll_no = int(input("Enter roll number: "))
    db = connect_db()
    cursor=db.cursor()
    cursor.execute(
        "select * from student where name = %s and roll_no = %s",
        (name,roll_no)
    )
    student=cursor.fetchone()
    if student:
        print(student)
    else:
        print("student not found")
    cursor.close()
    db.close()  


# update student
def update_student():
    name = input("Enter student name: ")
    roll_no = int(input("Enter roll number: "))
    db=connect_db()
    cursor=db.cursor()
    cursor.execute(
        "select * from student where name = %s and roll_no = %s",
        (name,roll_no)
    )
    student=cursor.fetchone()
    if not student:
        print("NO such student present")
    else:
        mobile_no = int(input("Enter mobile number: "))
        Class=input("Enter student class :")
        house=input('Enter house :')
        address=input("Enter address :")
        cursor.execute(
    """
    UPDATE student
    SET name = %s,
        mobile_no = %s,
        Class = %s,
        house = %s,
        address = %s
    WHERE roll_no = %s
    """,
    (name, mobile_no, Class, house, address, roll_no)
    )
    db.commit()
    cursor.close()
    db.close()  

#view all student info
def view_all():
    passwd=input('Enter password :')
    if passwd !="12345678":
        print("Wrong password")
        return
    db = connect_db()
    cursor= db.cursor()
    cursor.execute("select * from student"
    )
    student=cursor.fetchall()
    print(student)
    db.commit()
    cursor.close()
    db.close()
add_student()
#show_student_info()
# update_student()
#view_all()
del_student()
