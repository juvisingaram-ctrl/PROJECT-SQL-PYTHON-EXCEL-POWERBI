 
 --reasons for students failed

select M.Reasons_for_pass_fail,count(distinct M.students_id) as totalstudents from sem_wise S inner join mocktest_dataset M on S.admissionnumber=M.students_id 
and S.semester=M.semester where S.result='fail'group by M.Reasons_for_pass_fail order by totalstudents desc;

--list of students failed according to semesters 
select
S.AdmissionNumber as studentid,
S.result,
S.semester
from sem_wise s
where S.result='fail';

--Academically failed but still got placed
select distinct
S.AdmissionNumber as student_id,
P.job_role,
P.company_name
from sem_wise S inner join placements P on S.AdmissionNumber=P.student_id where S.result='fail';