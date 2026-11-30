
CREATE DATABASE db_temp1;
DROP DATABASE db_temp1;


CREATE DATABASE university_db;
USE university_db;

CREATE TABLE Department (
    dept_id INT PRIMARY KEY,
    dept_name VARCHAR(50) UNIQUE NOT NULL,
    hod VARCHAR(50)
);

CREATE TABLE Students (
    student_id INT PRIMARY KEY,
    student_name VARCHAR(50) NOT NULL,
    gender ENUM('Male','Female'),
    city VARCHAR(50),
    dept_id INT,
    admission_year INT,
    FOREIGN KEY (dept_id) REFERENCES Department(dept_id)
);

CREATE TABLE Courses (
    course_id INT PRIMARY KEY,
    course_name VARCHAR(50),
    credits INT CHECK (credits BETWEEN 2 AND 6)
);

CREATE TABLE Enrollment (
    enroll_id INT PRIMARY KEY,
    student_id INT,
    course_id INT,
    marks INT CHECK (marks BETWEEN 0 AND 100),
    FOREIGN KEY (student_id) REFERENCES Students(student_id),
    FOREIGN KEY (course_id) REFERENCES Courses(course_id)
);

INSERT INTO Department VALUES
(1,'CS','Dr Sharma'),
(2,'IT','Dr Patil'),
(3,'ME','Dr Pawar'),
(4,'AIML','Dr Powar'),
(5,'DS','Dr Jadhav'),
(6,'AE','Dr Kadam'),
(7,'CE','Dr Shinde'),
(8,'EC','Dr Deshmukh');

INSERT INTO Students VALUES
(1,'Rahul Sharma','Male','Mumbai',1,2024),
(2,'Priya Patil','Female','Pune',2,2024),
(3,'Amit Pawar','Male','Thane',3,2023),
(4,'Sneha Powar','Female','Navi Mumbai',4,2024),
(5,'Rohit Jadhav','Male','Nashik',5,2023),
(6,'Pooja Kadam','Female','Panvel',6,2024),
(7,'Akash Shinde','Male','Nagpur',7,2022),
(101,'Amit','Male','Mumbai',1,2023),
(102,'Priya','Female','Pune',2,2023),
(103,'Rahul','Male','Nashik',1,2022),
(104,'Sneha','Female','Mumbai',3,2021),
(105,'Rohan','Male','Nagpur',2,2023),
(106,'Neha','Female','Pune',4,2022),
(107,'Ajay','Male','Thane',1,2021),
(108,'Pooja','Female','Mumbai',7,2023),
(109,'Vikas','Male','Pune',7,2022),
(110,'Kiran','Female','Nashik',8,2021),
(111,'Arjun','Male','Mumbai',3,2023),
(112,'Reema','Female','Nagpur',4,2022),
(113,'Sagar','Male','Pune',5,2021),
(114,'Anjali','Female','Thane',6,2023),
(115,'Mohit','Male','Mumbai',8,2022);

INSERT INTO Courses VALUES
(1,'DBMS',4),
(2,'Java',5),
(3,'Python',4),
(4,'Web Technology',3),
(5,'Data Structures',5),
(6,'Computer Networks',4),
(7,'Software Engineering',3),
(8,'Operating Systems',4),
(9,'Java Programming',4),
(10,'Python Programming',4),
(11,'Machine Learning',5),
(12,'AI Fundamentals',5),
(13,'Cloud Computing',4),
(14,'Cyber Security',4),
(15,'Big Data',5);

INSERT INTO Enrollment VALUES
(1,1,1,85),
(2,2,2,78),
(3,3,3,90),
(4,4,4,65),
(5,5,5,88),
(6,6,6,72),
(7,7,7,95),
(8,101,8,85),
(9,102,9,90),
(10,103,10,78),
(11,104,11,88),
(12,105,12,76),
(13,106,13,81),
(14,107,14,93),
(15,108,15,89);

SELECT * FROM Department;
SELECT * FROM Students;
SELECT * FROM Courses;
SELECT * FROM Enrollment;

INSERT INTO Students VALUES
(116,'Raj','Male','Mumbai',1,2024);

SELECT * FROM Students;

select * from  Students where student_name= "Kiran";

#update Operation
Update Students set city= "Thane" where student_id="115";

#delete operation
delete from Students 
where student_id=116;

select * from  Students where student_name= "Rahul";

UPDATE Students
SET admission_year = 2021
WHERE student_id = 105;

Select * FROM Students where admission_year=2021;

select * from Students where city="Mumbai";

#ends with A
select * from  Students where student_name like '%A';

#Starts with A
select * from  Students where student_name like 'A%';

#In between anywhere
select * from  Students where student_name like '%A%';

select * from  Students where student_name like 'K%';

select student_name from Students where gender="Female";

#gives the count
select count(*) from Students where gender="Female";

select * from Students where gender="Female"and city="Mumbai";

#order by
select * from Students order by student_name;

#arrange data in desc order by student_name
select * from Students order by student_name desc;

SELECT * FROM Enrollment;
SELECT * FROM Enrollment order by marks asc;

#find highest marks from the table
SELECT Max(marks) FROM Enrollment;

#find lowest marks from the table
SELECT Min(marks) FROM Enrollment;

#find Avg 
SELECT Avg(marks) FROM Enrollment;

#find Sum 
SELECT Sum(marks) FROM Enrollment;

#Group by
select dept_id,
count(*) AS Total_Students
from Students
group by dept_id;

select student_id,dept_id from Students;

select course_id,
count(*) AS Total_Students
from Enrollment
group by course_id;

#avg marks of each course groupedby course_id
select course_id,
Avg(marks)
from Enrollment
group by course_id;

#count of students as per the city 
select city,
COUNT(*) AS Total_Students
from Students
group by city;

#which dept have more than 2 students
select dept_id, 
count(*)
from Students
group by dept_id
having count(*)>2;

select dept_id, 
count(*)
from Students
group by dept_id
having count(*)>3;


SELECT course_id,
COUNT(*) 
FROM Enrollment
GROUP BY course_id
having count(*)>0;

#course which has  avg marks greater than 80
SELECT course_id,
Avg(marks)
from Enrollment 
group by course_id
having Avg(marks)>80;

select *from Enrollment where student_id=104;
select *from Students where student_id=104;

Delete from Enrollment where student_id=104;
Delete from Students where student_id=104;
select *from Students;

#subQueries 
select * from Enrollment
where marks=(
select max(marks)
from Enrollment);

#get student data from student table: student from Amit's dept
select *from Students 
where dept_id=(
select dept_id
from Students 
where student_name='Amit');

select *from Students 
where city=(
select city
from Students 
where student_name='Amit');

#joins
Select s.student_name,
	   d.dept_name
from Students s
INNER JOIN Department d
ON s.dept_id = d.dept_id;

select * from Students;

#LEFT JOIN
Select s.student_name,
	   d.dept_name
from Students s
LEFT JOIN Department d
ON s.dept_id = d.dept_id;

#RIGHT JOIN
Select s.dept_name,
	   d.student_name
from Students s
RIGHT JOIN Department d
ON s.dept_id = d.dept_id;

#MULTIPLE JOIN
select s.student_name,
	   c.course_name,
	   e.marks
from Students s
JOIN Enrollment e
on s.student_id=e.student_id
join Courses c
On c.course_id= e.course_id;
 Call GetStudentsByDept(1);