drop table if exists #may;

with bank1 as
(
select * from dbo.bank_transactions where TransactionDate >= '2026-05-01' and TransactionDate< '2026-06-01'
)
select * into #may from bank1
select * from #may;

with bank1 as
(
select TransactionDate, count(TransactionID)as Total_Transaction,sum(Amount)as TotalAmount,avg(Amount)as AverageAmount 
from #may
group by TransactionDate
)
select * from bank1;




