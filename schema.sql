CREATE TABLE student (
  id INT PRIMARY KEY IDENTITY(1,1),
  first_name NVARCHAR(255) NOT NULL,
  last_name NVARCHAR(255) NOT NULL,
  grade_level NVARCHAR(255),
  gpa REAL
);
