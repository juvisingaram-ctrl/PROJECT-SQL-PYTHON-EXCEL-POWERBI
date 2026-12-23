select pizza_ingredients,count(order_id),pizza_name 
from regularclasses.dbo.pizza_sales
--where pizza_ingredients like '%The%'
group by pizza_ingredients,pizza_name