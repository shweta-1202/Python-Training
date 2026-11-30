leap_year=int(input("Enter the year:"))

if(leap_year % 4==0 and  leap_year % 100==0):
    print(f'{leap_year} it is leap year')
else:
     print(f'{leap_year} it is not  leap year')