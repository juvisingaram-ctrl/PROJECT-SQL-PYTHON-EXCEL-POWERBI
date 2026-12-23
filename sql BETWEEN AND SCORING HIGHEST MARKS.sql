--find students scoring the second highest marks

select fullname,semester,totalmarks
from regularclasses.dbo.semwise
where totalmarks=(
select max(totalmarks)
from regularclasses.dbo.semwise
where totalmarks < (
select max(totalmarks)
from regularclasses.dbo.semwise
    )
);

--find students scoring the third highest marks
select fullname,semester,totalmarks
from regularclasses.dbo.semwise
where totalmarks=(
select max(totalmarks)
from regularclasses.dbo.semwise
where totalmarks < (
select max(totalmarks)
from regularclasses.dbo.semwise
where totalmarks < (
select max(totalmarks)
from regularclasses.dbo.semwise
    )
 )
)


SELECT FullName,Branch,semester,TotalMarks,
DENSE_RANK() over(partition by branch  
order by totalmarks desc) as branch_rank

FROM regularclasses.dbo.semwise



--BETWEEN in sql
select fullname,date_of_joining from regularclasses.dbo.semwise
where date_of_joining BETWEEN '2020-09-08' and '2021-09-08';

select fullname,totalmarks from regularclasses.dbo.semwise
where totalmarks between 700 and 750;

select fullname,totalmarks from regularclasses.dbo.semwise
where totalmarks between 450 and 500;

