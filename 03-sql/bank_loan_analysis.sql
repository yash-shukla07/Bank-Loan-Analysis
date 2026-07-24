use bank;

-- TABLE VALIDATION

select * from train limit 10;
select * from test limit 10;
describe train;
describe test;


-- KPI ANALYSIS

-- total applications
select count(*) as total_applications from train;

-- good loan vs bad loan count and percentage
select
sum(loan_status_flag) as good_loans,
count(*) - sum(loan_status_flag) as bad_loans,
count(*) as total_loans,
round(sum(loan_status_flag) * 100 / count(*), 2) as good_loan_percentage,
round((count(*) - sum(loan_status_flag)) * 100 / count(*), 2) as bad_loan_percentage
from train;

-- average credit score
select round(avg(credit_score), 0) as avg_credit_score from train;

-- average annual income
select round(avg(annual_income), 0) as avg_annual_income from train;

-- average loan amount
select round(avg(current_loan_amount), 0) as avg_loan_amount from train;

-- average monthly debt
select round(avg(monthly_debt), 0) as avg_monthly_debt from train;


-- LOAN STATUS ANALYSIS


select
loan_status,
count(*) as total_count,
round(count(*) * 100 / (select count(*) from train), 2) as percentage,
round(avg(credit_score), 0) as avg_credit_score,
round(avg(annual_income), 0) as avg_annual_income,
round(avg(monthly_debt), 0) as avg_monthly_debt,
round(avg(current_loan_amount), 0) as avg_loan_amount
from train
group by loan_status;


-- CREDIT SCORE ANALYSIS


select
case
	when credit_score >= 800 then 'exceptional'
	when credit_score >= 750 and credit_score < 800 then 'good'
	when credit_score >= 650 and credit_score < 750 then 'average'
	when credit_score >= 550 and credit_score < 650 then 'poor'
	else 'very poor'
    end as credit_score_group,
count(*) as total_loans,
round(count(case when loan_status_flag = 1 then 1 end) * 100 / count(*), 2) as good_loan_percentage,
round(count(case when loan_status_flag = 0 then 1 end) * 100 / count(*), 2) as bad_loan_percentage
from train
group by credit_score_group
order by bad_loan_percentage desc;


-- HOME OWNERSHIP ANALYSIS


select
home_ownership,
count(*) as total_loans,
round(count(case when loan_status_flag = 1 then 1 end) * 100 / count(*), 2) as good_loan_percentage,
round(count(case when loan_status_flag = 0 then 1 end) * 100 / count(*), 2) as bad_loan_percentage
from train
group by home_ownership
order by bad_loan_percentage desc;


-- PURPOSE ANALYSIS

select
purpose,
count(*) as total_loans,
round(count(case when loan_status_flag = 1 then 1 end) * 100 / count(*), 2) as good_loan_percentage,
round(count(case when loan_status_flag = 0 then 1 end) * 100 / count(*), 2) as bad_loan_percentage
from train
group by purpose
order by bad_loan_percentage desc;

-- TERM ANALYSIS

select
term,
count(*) as total_loans,
round(count(case when loan_status_flag = 1 then 1 end) * 100 / count(*), 2) as good_loan_percentage,
round(count(case when loan_status_flag = 0 then 1 end) * 100 / count(*), 2) as bad_loan_percentage
from train
group by term
order by bad_loan_percentage desc;


-- EMPLOYMENT ANALYSIS

create view  job_tenure_band as
select
case
	when years_in_current_job is null then 'not specified'
	when years_in_current_job = '< 1 year' then '0-1 year'
	when years_in_current_job = '1 year' then '1 year'
	when years_in_current_job in ('2 years','3 years','4 years') then '2-4 years'
	when years_in_current_job in ('5 years','6 years','7 years') then '5-7 years'
	when years_in_current_job in ('8 years','9 years') then '8-9 years'
	when years_in_current_job = '10+ years' then '10+ years'
	else 'unknown'
    end as job_tenure_band,
count(*) as total_loans,
round(count(case when loan_status_flag = 1 then 1 end) * 100 / count(*), 2) as good_loan_percentage,
round(count(case when loan_status_flag = 0 then 1 end) * 100 / count(*), 2) as bad_loan_percentage
from train
group by job_tenure_band
order by bad_loan_percentage desc;


-- RISK ANALYSIS


-- bankruptcies vs default rate
select
bankruptcies,
count(*) as total_loans,
round(count(case when loan_status_flag = 1 then 1 end) * 100 / count(*), 2) as good_loan_percentage,
round(count(case when loan_status_flag = 0 then 1 end) * 100 / count(*), 2) as bad_loan_percentage
from train
group by bankruptcies
order by bankruptcies;

-- tax liens vs default rate
select
tax_liens,
count(*) as total_loans,
round(count(case when loan_status_flag = 1 then 1 end) * 100 / count(*), 2) as good_loan_percentage,
round(count(case when loan_status_flag = 0 then 1 end) * 100 / count(*), 2) as bad_loan_percentage
from train
group by tax_liens
order by tax_liens;

-- number of credit problems vs default rate
select
number_of_credit_problems,
count(*) as total_loans,
round(count(case when loan_status_flag = 1 then 1 end) * 100 / count(*), 2) as good_loan_percentage,
round(count(case when loan_status_flag = 0 then 1 end) * 100 / count(*), 2) as bad_loan_percentage
from train
group by number_of_credit_problems
order by number_of_credit_problems;


-- INCOME ANALYSIS

CREATE  VIEW  income_band as
select


case
	when annual_income < 500000 then 'low (below 5l)'
	when annual_income < 1000000 then 'medium (5l-10l)'
	when annual_income < 2000000 then 'high (10l-20l)'
	else 'very high (above 20l)'
    end as income_band,
count(*) as total_loans,
round(count(case when loan_status_flag = 1 then 1 end) * 100 / count(*), 2) as good_loan_percentage,
round(count(case when loan_status_flag = 0 then 1 end) * 100 / count(*), 2) as bad_loan_percentage
from train
group by income_band
order by bad_loan_percentage desc;




