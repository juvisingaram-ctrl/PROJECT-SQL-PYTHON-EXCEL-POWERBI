with sem_1 as
(
select AdmissionNUmber,FullName,Branch,TotalMarks as sem1 from semwise where semester='sem1'),

sem_2 as(
select AdmissionNUmber,FullName,Branch,TotalMarks as sem2 from semwise where semester='sem1'),

sem_3 as( 
select AdmissionNUmber,FullName,Branch,TotalMarks as sem3 from semwise where semester='sem3'),

sem_4 as( 
select AdmissionNUmber,FullName,Branch,TotalMarks as sem4 from semwise where semester='sem4'),

sem_5 as (
select AdmissionNUmber,FullName,Branch,TotalMarks as sem5 from semwise where semester='sem5'),

sem_6 as(
select AdmissionNUmber,FullName,Branch,TotalMarks as sem6 from semwise where semester='sem6'),

sem_7 as(
select AdmissionNUmber,FullName,Branch,TotalMarks as sem7 from semwise where semester='sem7'),

sem_8 as(
select AdmissionNUmber,FullName,Branch,TotalMarks as sem8 from semwise where semester='sem8')


select A.*,B.sem2,C.sem3,D.sem4,E.sem5,F.sem6,G.sem7,H.sem8  from sem_1 A inner join sem_2 B on a.AdmissionNUmber=b.AdmissionNUmber
inner join sem_3 C on a.AdmissionNUmber=c.AdmissionNUmber inner join sem_4 D on a.AdmissionNUmber=d.AdmissionNUmber 
inner join sem_5 E on a.AdmissionNUmber=e.AdmissionNUmber  inner join sem_6 F on a.AdmissionNUmber=e.AdmissionNUmber  
inner join sem_7 G on a.AdmissionNUmber=e.AdmissionNUmber inner join sem_8 H on a.AdmissionNUmber=e.AdmissionNUmber  



