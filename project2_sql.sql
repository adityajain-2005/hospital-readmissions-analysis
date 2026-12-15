create database project2;
use project2;
select count(*)as total_rows from patient;
select * from patient limit 10;
alter table patient modify admission_date datetime;
alter table patient modify discharge_date datetime;
set sql_safe_updates=0;
update patient set age =NULL where age is NULL or trim(age)=""; 
alter table patient modify age int;
select department,primary_diagnosis,(sum(readmitted_30d="yes")/count(*))*100  as return_percentage from patient
group by department,primary_diagnosis
order by return_percentage desc;
select discharge_status,(sum(readmitted_30d="yes")/count(*))*100 as readmission_rate  from patient
group by discharge_status 
order by readmission_rate desc;
select
case
when length_of_stay_days <=3 then "1-3 days"
when length_of_stay_days <=7 then "4-7 days"
else "8+days"
end as stay_bucket,
count(*) as total_cases,
(sum(readmitted_30d="yes")/count(*))*100 as readmission_rate from patient
group by stay_bucket
order by readmission_rate desc;

select department, round(sum(billing_amount),2) as total_amount,round(avg(billing_amount),2)as avg_amount
from patient group by department
order by avg_amount desc;


select primary_diagnosis,department,
count(admission_id)/(select count(*) from patient)*100 as patients_pct 
from patient
group by primary_diagnosis,department order by patients_pct desc;
 