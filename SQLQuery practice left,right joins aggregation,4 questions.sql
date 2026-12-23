select  (AdmissionNumber) 
      , (FullName) 
      , (Branch)
      , (IntermediateGroup)
      , (IntermediateMarks) 
      ,count(Semester) as total_sem
      ,sum(TotalMarks) as total_marks
      , DOB 
      , Date_of_Joining 
      into #test from regularclasses.dbo.sem_wise
      group by  AdmissionNumber, FullName , Branch, IntermediateGroup , IntermediateMarks, DOB, Date_of_Joining 

select a.*,b.* from #test a left join dbo.placements b on a.AdmissionNumber=b.student_id 
select a.*,b.* from #test a right join dbo.placements b on a.AdmissionNumber=b.student_id 

select a.branch,count(b.student_id) from #test a right join dbo.placements b on a.AdmissionNumber=b.student_id group by a.branch

select avg(b.package_lpa)as averagesalary from #test a left join dbo.placements b on a.AdmissionNumber=b.student_id 

select sum(a.total_marks)as totalmarks from #test a right join dbo.placements b on a.AdmissionNumber=b.student_id 

select max(b.package_lpa)as maxsalary from #test a left join dbo.placements b on a.AdmissionNumber=b.student_id


--to access or find duplicate values

select branch,count(branch) from #test group by branch

--how many students got job in how many companies

select student_id,company_name,count(distinct job_id) from dbo.[placements ] group by student_id,company_name order by student_id

--1.average of pass students

select avg (total_marks) as averagepassmarks from #test a right join dbo.[placements ] b on a.AdmissionNumber=b.student_id where a.total_marks>=4000

--2.average of fail students

select avg(total_marks)as averagefailmarks from #test a right join dbo.[placements ] b on a.AdmissionNumber=b.student_id where a.total_marks<=4000

--3.how many students got placed who has more than 900 marks in intermediate

select count(*) as total_placed from  #test a inner join dbo.[placements ] b on a.AdmissionNumber=b.student_id where a.IntermediateMarks>=900
and offer_status='selected'

--by branch how many students got placed
select branch,count(branch) from #test a inner join dbo.[placements ] b on a.AdmissionNumber=b.student_id where b.offer_status='selected'  group by branch


