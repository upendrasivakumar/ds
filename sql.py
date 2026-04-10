import mysql.connector

conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root@123",
        database="wallmart"
    )

print("Connected successfully")



tableCreation="""
create table if not exists student(
    id int primary key ,
    name varchar(50) not null,
    dept varchar(50),
    age int,
    email varchar(50) not null unique
)
"""

print("database connected successfully")


cursor__=conn.cursor() 
cursor__.execute(tableCreation)

print("table created successfully")


while True:
    
    print("1. add student")
    print("2. read students")
    print("3. update student")
    print("4. delete student")
    print("5. exit")

    o=int(input("enter your choice here :-- "))

    if o == 1:
        i=int(input("enter id here :-- "))
        n =input("enter name here :-- ")
        d =input("enter department here :-- ")
        a = int(input("enter age here :-- "))
        e =input("enter email here :-- ")
        queryInsertingStu="insert into student (id,name,dept,age,email) values (%s,%s,%s,%s,%s)"
        data=(i,n,d,a,e) 
        cursor__.execute(queryInsertingStu,data) 
        conn.commit() 
        print("student added successfully.....")

    elif o == 2: 
        queryReadingStu="select * from student"
        cursor__.execute(queryReadingStu)
        data=cursor__.fetchall()
        for i in data:
            print(i[1],i[2],i[3],i[4])
        # print("got all emps",data)

    elif o == 3:

        queryReadingStu="select * from  student"
        cursor__.execute(queryReadingStu)
        data=cursor__.fetchall()
        for i in data:
            print(i[0],i[1],i[2],i[3],i[4])

        id=int(input("enter student id to update the details of student :-- "))
        idTobeUpdated=int(input("enter id here to update:-- "))
        ag=int(input("enter age here :-- "))

        queryUpdateStu ="update student set age=%s,id=%s where id = %s"
        data=(ag,idTobeUpdated,id)   
        cursor__.execute(queryUpdateStu,data)
        conn.commit()

        print("student updated successfyully....")

    elif o == 4:
        queryReadingStu="select * from student"
        cursor__.execute(queryReadingStu)
        data=cursor__.fetchall()
        for i in data:
            print(i[0],i[1],i[2],i[3],i[4])

        print("choose id to dlete student")   
        id=int(input("enter id to dleete student :--  "))
        queryDeleteStu="delete from student where id =%s"
        data=(id,)
        cursor__.execute(queryDeleteStu,data)
        conn.commit()


        print("student deleted successfully....") 
    else:
        break;

