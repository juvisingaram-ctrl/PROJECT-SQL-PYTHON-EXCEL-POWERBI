# Project 2: Supermarket Sales Analysis Using Python
# Assume that you own a supermarket and want to analyze its sales performance over the last 10 years.
# Write a Python program to store and analyze the supermarket's sales data for each of the last 10 years. Use appropriate Python data types such as integers, floats, strings, lists, tuples, sets, dictionaries, and booleans wherever applicable.
# Use Python's built-in functions and data type methods, such as "type()", "len()", "sum()", "max()", "min()", "sorted()", "append()", "insert()", "remove()", "count()", "index()", "keys()", "values()", and "items()", wherever applicable.
# Your program should display the annual sales for all 10 years, calculate the total and average sales, identify the highest and lowest sales years, sort the sales data, and compare the supermarket's sales performance across the 10 years.
# Finally, display the results clearly and use the "type()" function to identify the data types of the variables used in the program.

#Hotel name
Hotel_name = "Raghu Food Court"
profit = True
items_categories ={"Dose","Idli","Poori"}
Dose_sales_in_10_year = [7384920, 2847193, 6102948, 8857319, 4920184, 3746192, 5029384, 6938471, 1472940, 9283741]
Idli_sales_in_10_year = [1284563, 4519284, 8731045, 2394812, 6047391, 3182940, 9461028, 5527391, 7810492, 1938472]
Poori_sales_in_10_year = [1832049, 4519283, 7263541, 2981045, 6304952, 8157394, 3492810, 5726194, 9048152, 2615483]

years=[2010,2011,2012,2013,2014,2015,2016,2017,2018,2019]
sales=[]

for i in range(10):
        total_yearly_sales= Dose_sales_in_10_year[i] + Idli_sales_in_10_year[i] + Poori_sales_in_10_year[i]
        sales.append(total_yearly_sales)

yearly_sales = dict(zip(years,sales))
items_available=list(items_categories)
#max and mini
max_sales=max(yearly_sales.values())
min_sales=min(yearly_sales.values())

#print(yearly_sales)
#Dose total sales and average sales
total_Dose_sales = sum(Dose_sales_in_10_year)
average_Dose_sales = total_Dose_sales/len(years)
#Idli total sales and average sales
total_Idli_sales = sum(Idli_sales_in_10_year)
average_Idli_sales = total_Idli_sales/len(years)
#Poori total sales and average sales
total_Poori_sales = sum(Poori_sales_in_10_year)
average_Poori_sales = total_Poori_sales/len(years)

#Total sales and average sales
total_sales = total_Dose_sales+total_Idli_sales+total_Poori_sales
average_total_10_years_sales = total_sales/len(years)


print("Hotel Name is "+Hotel_name,".",
      "is hotel in profit",profit,".",
      "Hotel past 10 year sales is",total_sales,".",
      "Average sales of 10 years is",average_total_10_years_sales,".",
      "Sales years range is from",years[0],"to",years[len(years)-1],".",
      "Items that available in hotel are",items_available[0],",",items_available[1],",",items_available[2],".",
      "Dose dish total sales in 10 years is",total_Dose_sales,".",
      "Average Dose dish sales in 10 years is",average_Dose_sales,".",
      "Idli dish total sales in 10 years is",total_Idli_sales,".",
      "Average Idli dish sales in 10 years is",average_Idli_sales,".",
      "Poori dish total sales in 10 years is",total_Poori_sales,".",
      "Average Poori dish sales in 10 years is",average_Poori_sales,".",
      "Highest sales from all 10 years is",max_sales,".",
      "lowest sales from all 10 years is",min_sales,".",
      "Hotel sales in year",years[0],"is",yearly_sales[2010],",",
      "Hotel sales in year",years[1],"is",yearly_sales[2011],",",
      "Hotel sales in year",years[2],"is",yearly_sales[2012],",",
      "Hotel sales in year",years[3],"is",yearly_sales[2013],",",
      "Hotel sales in year",years[4],"is",yearly_sales[2014],",",
      "Hotel sales in year",years[5],"is",yearly_sales[2015],",",
      "Hotel sales in year",years[6],"is",yearly_sales[2016],",",
      "Hotel sales in year",years[7],"is",yearly_sales[2017],",",
      "Hotel sales in year",years[8],"is",yearly_sales[2018],",",
      "Hotel sales in year",years[9],"is",yearly_sales[2019],".",
      )

#-----------------------------------------------Output :------------------------------------------------------
# Hotel Name is Raghu Food Court.
# is hotel in profit True . 
# Hotel past 10 year sales is 159421613 . 
# Average sales of 10 years is 15942161.3 . 
# Sales years range is from 2010 to 2019 . 
# Items that available in hotel are Idli , Dose , Poori . 
# Dose dish total sales in 10 years is 56583292 . 
# Average Dose dish sales in 10 years is 5658329.2 . 
# Idli dish total sales in 10 years is 50897418 . 
# Average Idli dish sales in 10 years is 5089741.8 . 
# Poori dish total sales in 10 years is 51940903 . 
# Average Poori dish sales in 10 years is 5194090.3 . 
# Highest sales from all 10 years is 22097534 . 
# lowest sales from all 10 years is 10501532 . 
# Hotel sales in year 2010 is 10501532 , 
# Hotel sales in year 2011 is 11885760 , 
# Hotel sales in year 2012 is 22097534 , 
# Hotel sales in year 2013 is 14233176 , 
# Hotel sales in year 2014 is 17272527 , 
# Hotel sales in year 2015 is 15086526 , 
# Hotel sales in year 2016 is 17983222 , 
# Hotel sales in year 2017 is 18192056 , 
# Hotel sales in year 2018 is 18331584 , 
# Hotel sales in year 2019 is 13837696 .

