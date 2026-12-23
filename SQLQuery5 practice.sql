select max(distinct DOB)as max_DOB from regularclasses.dbo.sem_wise
select avg(intermediatemarks)as avg_marks from regularclasses.dbo.sem_wise
select count(distinct FullName) from sem_wise where branch='IT'

 select * from regularclasses.dbo.placements where job_type='internship'
 select min(Price_USD)as min_price from regularclasses.dbo.cars_2010_2020 group by Make