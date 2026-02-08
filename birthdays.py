from datetime import datetime, timedelta

def get_upcoming_birthdays(users = list, *args, **kwargs) -> list:      # users = list, args and kwargs are to prevent TypeError when either none or >1 arguments are passed 
    birthdays = []
    today = datetime.today().date()
    
    try:
        for i in users:
            
            birthday = datetime.strptime(i['birthday'], '%Y.%m.%d').date().replace(year = today.year)       # getting b-day date and changing the year to now 
            
            if birthday < today:
                birthday = birthday.replace(year = today.year + 1)      # if b-day already was this year check for the next year, relevant for dec 31 -> jan 1


            if 0 <= (birthday - today).days <= 7:       # in next seven days?
                congratulation_date = birthday
               
                # adding +2 / +1 for sat and sun
                weekday = congratulation_date.weekday() 
                if weekday == 5:
                    congratulation_date += timedelta(days = 2)
                elif weekday == 6:
                    congratulation_date += timedelta(days = 1)
                
                birthdays.append({
                    'name': i['name'],
                    'congratulation_date': congratulation_date.strftime('%Y.%m.%d')
                })
        
        return birthdays

    except (ValueError, TypeError, KeyError):
        print('Incorrect input format! Expecting list of dicts: {\'name\': str, \'birthday\': \'YYYY.mm.dd\'}')
        return
    