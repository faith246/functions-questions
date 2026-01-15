def age_category_checker(current_year,year_of_birth):
    age=current_year-year_of_birth
    if age<=12:
         print("child")
    elif 12 > age<=19:
         print("normal usage")
    elif 19> age <= 59:
         print("adult")   
    else:
         print("senior citizen")
print(age_category_checker(2026,1990))