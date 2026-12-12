CREATE TABLE dbo.Achievements
(
    Id INT IDENTITY(1,1) NOT NULL,
    StudentId INT NOT NULL,
    SubjectId INT NOT NULL,
    Assesment INT NOT NULL,

    CONSTRAINT PK_Achievements
        PRIMARY KEY (Id),

    CONSTRAINT FK_Achievements_Students
        FOREIGN KEY (StudentId)
        REFERENCES dbo.Student(Id),

    CONSTRAINT FK_Achievements_Subjects
        FOREIGN KEY (SubjectId)
        REFERENCES dbo.Subjects(Id),

    CONSTRAINT CK_Achievements_Assesment
        CHECK (Assesment BETWEEN 1 AND 12)
);

SET NOCOUNT ON;

-- Вибираємо дві групи, у яких є студенти
SELECT TOP (2)
    G.Id AS GroupId,
    ROW_NUMBER() OVER (ORDER BY G.Id) AS GroupNum
INTO #SelectedGroups
FROM dbo.Groups AS G
WHERE EXISTS
(
    SELECT 1
    FROM dbo.Student AS S
    WHERE S.GroupId = G.Id
)
ORDER BY G.Id;

-- Формуємо список студентів двох груп
SELECT
    G.GroupNum,
    S.Id AS StudentId,
    ROW_NUMBER() OVER (
        PARTITION BY G.GroupNum ORDER BY S.Id
    ) AS StudentNum
INTO #StudentPool
FROM dbo.Student AS S
INNER JOIN #SelectedGroups AS G
    ON G.GroupId = S.GroupId;

-- Формуємо список предметів
SELECT
    Id AS SubjectId,
    ROW_NUMBER() OVER (ORDER BY Id) AS SubjectNum
INTO #SubjectPool
FROM dbo.Subjects;

IF (SELECT COUNT(*) FROM #SelectedGroups) <> 2
   OR NOT EXISTS (SELECT 1 FROM #SubjectPool)
BEGIN
    DROP TABLE #StudentPool;
    DROP TABLE #SubjectPool;
    DROP TABLE #SelectedGroups;

    THROW 50001,
        'Потрібні дві групи зі студентами та хоча б один предмет.',
        1;
END;

-- Створюємо 30 оцінок: по 15 для кожної групи
;WITH Numbers AS
(
    SELECT V.N
    FROM (VALUES
        (1),(2),(3),(4),(5),
        (6),(7),(8),(9),(10),
        (11),(12),(13),(14),(15),
        (16),(17),(18),(19),(20),
        (21),(22),(23),(24),(25),
        (26),(27),(28),(29),(30)
    ) AS V(N)
),
Assignments AS
(
    SELECT
        N,
        CASE WHEN N <= 15 THEN 1 ELSE 2 END AS GroupNum,
        (N - 1) % 15 AS PositionNum
    FROM Numbers
)
INSERT INTO dbo.Achievements
    (StudentId, SubjectId, Assesment)
SELECT
    S.StudentId,
    P.SubjectId,
    7 + (A.N % 6) AS Assesment
FROM Assignments AS A
INNER JOIN #StudentPool AS S
    ON S.GroupNum = A.GroupNum
   AND S.StudentNum =
       (A.PositionNum %
        (SELECT COUNT(*)
         FROM #StudentPool
         WHERE GroupNum = A.GroupNum)) + 1
INNER JOIN #SubjectPool AS P
    ON P.SubjectNum =
       ((A.PositionNum +
         CASE WHEN A.GroupNum = 2 THEN 1 ELSE 0 END)
        % (SELECT COUNT(*) FROM #SubjectPool)) + 1;

DROP TABLE #StudentPool;
DROP TABLE #SubjectPool;
DROP TABLE #SelectedGroups;