select getdate() as todaysdatetime
select cast(getdate()as date)as todaysdate
select cast(getdate()as time)as todaystime
select current_timestamp as systemdatetime
select SYSDATETIME()as crrentdatetime
select GETUTCDATE()as UTCDATETime,SYSUTCDATETIME()as preciseUTC
select day('2025-12-06')as daynumber;
select month('2024-08-24')as month_number;
select year('2021-08-26')as year_number;

select distinct admissionnumber,fullname,DOB,
day(DOB)as birthday,month(DOB)as birthmonth,
year(DOB)as birthyear,year(date_of_joining)as joiningyear
from regularclasses.dbo.semwise

select distinct admissionnumber,fullname,Date_of_joining,
DATEPART(YEAR,Date_of_joining)AS JOININGYEAR,
DATEPART(MONTH,Date_of_joining)AS JOININGMONTH,
DATEPART(DAY,Date_of_joining)AS JOININGDAY,
DATEPART(QUARTER,Date_of_joining)AS JOININGQUARTER,
DATEPART(WEEK,Date_of_joining)AS JOININGWEEK,
DATEPART(DAYOFYEAR,Date_of_joining)AS JOININGDAYOFYEAR,
DATEPART(WEEKDAY,Date_of_joining)AS JOININGWEEKDAY
from regularclasses.dbo.semwise

select distinct admissionnumber,fullname,DOB,
DATENAME(MONTH,DOB)as BIRTHNAMEMONTH,
DATENAME(WEEKDAY,DOB)as BIRTHDAYNAME,
DATENAME(YEAR,DOB)as BIRTHNAMEYEAR
from regularclasses.dbo.semwise

select distinct admissionnumber,fullname,Date_of_joining,
DATEADD(DAY,12,Date_of_joining)AS AFTER10DAYS,
 DATEADD(MONTH,4,Date_of_joining)AS AFTER4MONTHS,
 DATEADD(DAY,-10,Date_of_joining)AS BEFORE10DAYS,
 DATEADD(YEAR,4,Date_of_joining)AS AFTER4YEARS
from regularclasses.dbo.semwise

SELECT DATEDIFF(DAY,'2026-08-06','2026-09-14')

select distinct admissionnumber,fullname,Date_of_joining,
DATEDIFF(DAY,Date_of_joining,GETDATE())AS DAYSINCEJOINING,
DATEDIFF(YEAR,Date_of_joining,GETDATE())AS EXPECTEDYEAR,
DATEDIFF(MONTH,Date_of_joining,GETDATE())AS YEARINCEJOINING
from regularclasses.dbo.semwise

select distinct admissionnumber,fullname,Date_of_joining,
EOMONTH(Date_of_joining,2)AS NEXT2MONTHSEND,
EOMONTH(Date_of_joining,-3)AS PREVIOUS3MONTHSEND
from regularclasses.dbo.semwise

select DATEFROMPARTS(2025,12,06)as date;
select distinct admissionnumber,fullname,Date_of_joining,
DATEFROMPARTS(YEAR(Date_of_joining),MONTH(Date_of_joining),DAY(Date_of_joining))
from regularclasses.dbo.semwise

select distinct admissionnumber,fullname,DOB,
FORMAT(CAST(DOB AS DATE),'dd-MM-yyyy')as format1,
FORMAT(CAST(DOB AS DATE),'dd/MM/yyyy')as format2
from regularclasses.dbo.semwise

select ISDATE('20261125')as validdate,ISDATE('apple')as invalidate;


select distinct admissionnumber,fullname,DOB,
CONVERT(VARCHAR(10),CAST(DOB AS DATE), 101)AS USFORMAT,
CONVERT(VARCHAR(10),CAST(DOB AS DATE), 103)AS INDIANFORMAT,
CONVERT(VARCHAR(10),CAST(DOB AS DATE), 105)AS DASHFORMAT,
CONVERT(VARCHAR(10),CAST(DOB AS DATE), 23)AS ISOFORMAT
from regularclasses.dbo.semwise

SELECT TRY_CONVERT(DATE,'31/01/2003',103)AS VALIDDATE,
 TRY_CONVERT(DATE,'31/01/2003',103)AS INVALIDDATE;

 --STUDENTS BORN IN 2004
 select distinct admissionnumber,fullname,DOB from regularclasses.dbo.semwise where year(DOB)=2004

 --students admiited in 2001
 select distinct admissionnumber,fullname,Date_of_joining from regularclasses.dbo.semwise
 where Date_of_Joining>='20210101' and Date_of_Joining<'20220101';
 
 --students born in january
  select distinct admissionnumber,fullname,DOB from regularclasses.dbo.semwise where month(DOB)=1;

  --birthdays this month
   select distinct admissionnumber,fullname,DOB from regularclasses.dbo.semwise 
   where month(dob)=month(getdate());

   --birthday today
   select distinct admissionnumber,fullname,DOB from regularclasses.dbo.semwise 
   where month(dob)=month(getdate()) and day(dob)=day(getdate());
































