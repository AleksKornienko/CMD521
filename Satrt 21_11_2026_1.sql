--SELECT S.FirstName +' '+S.LastName AS [ПІБ], S.BirthDay, S.email, S.Phone, G.Name, C.Name
--FROM Student AS S, 
--Groups AS G,
--Cafedra AS C

--WHERE S.GroupID = G.id AND S.CafedraID = C.id

--SELECT A2.Name [Назва Кафедри], A3.Name AS [Предмет], A4.Name AS [Група], A5.FirstName+' '+A5.LastName AS [Викладач]  
--FROM 
--Rozklad AS A1,
--Cafedra AS A2,
--Subjects AS A3,
--Groups AS A4,
--Teacher AS A5
--WHERE 
--A1.kafedra_id = A2.id AND A1.predmet_id = A3.id AND A1.group_id = A4.id AND A1.teacher_id = A5.id


--SELECT COUNT(DISTINCT Money) AS UniqueMoney
--FROM Student
----WHERE GroupID = 1 ;

--SELECT AVG(COALESCE(Money, 0.0)) AS UniqueMoney
--FROM Student
----WHERE GroupID = 1 ;


--SELECT AVG(DATEDIFF (DAY, BirthDay, GETDATE())/365.25) AS AverageAge
--FROM Student
----WHERE GroupID = 1 ;



--SELECT SUM(Money) AS AverageAge
--FROM Student


--SELECT MIN(Money) AS MinMoney,
--	   MAX(Money) AS MaxMoney,
--	   SUM(Money) AS SummMoney
--FROM Student


--SELECT MIN(BirthDay) AS [Найстарші студент],
--	   MAX(BirthDay) AS [Наймолодший студент]
	  
--FROM Student
--WHERE GroupID = 2; 
--SELECT A2.Name, A1.Money, COUNT(A1.GroupID) 
--FROM Student AS A1, Groups AS A2 
--WHERE A1.GroupID = A2.id
--GROUP BY A2.Name, A1.Money

--SELECT A2.Name, COUNT(*) AS StudentCount 
--FROM Student AS A1, Groups AS A2 
--WHERE A1.GroupID = A2.id
--GROUP BY A2.Name
--HAVING COUNT(*)>11

SELECT MAX(Money)
FROM Student;


SELECT S.FirstName +' '+S.LastName AS [ПІБ], S.BirthDay, S.email, S.Phone, G.Name, C.Name
FROM Student AS S, 
Groups AS G,
Cafedra AS C

WHERE S.GroupID = G.id AND S.CafedraID = C.id AND
Money = (SELECT MAX(Money) FROM Student)


SELECT * from Groups WHERE Name like '%1'

SELECT  A1.FirstName,A1.LastName,A1.email,A1.BirthDay, A2.Name FROM Student AS A1, Groups AS A2
WHERE GroupID IN (SELECT id from Groups WHERE Name like '%1') AND A1.GroupID = A2.id 





