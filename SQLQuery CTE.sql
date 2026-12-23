with table1 as
(
select *
from regularclasses.dbo.semwise where Branch='IT' and result='fail'
)
select * from table1

--how many students got job in each company
drop table if exists #test;
with by_company as 
(
select company_name, count(student_id)as total_students 
from regularclasses.dbo.placements
group by company_name 
)

select *
into #test from by_company where total_students>=2 order by total_students desc

select * from #test

with table1 as
(
select sum(package_lpa)as totalpackage 
from regularclasses.dbo.placements group by package_lpa
)
select * from table1

with table2 as
(
select AdmissionNumber,fullname,max(intermediatemarks)as maximum from dbo.semwise where Fullname='michael henry' group by AdmissionNumber,fullname
)
select * from table2

with table3 as
(
select AdmissionNumber,Branch,count(distinct intermediatemarks)as totalmarks from dbo.semwise where intermediatemarks>800 group by AdmissionNumber,Branch
)
select * from table3