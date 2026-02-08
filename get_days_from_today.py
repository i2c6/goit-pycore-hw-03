from datetime import datetime


def get_days_from_today(date = str, *args, **kwargs) -> int:    # date = str, args and kwargs are to prevent TypeError when either none or >1 arguments are passed

    try:
        date = datetime.strptime(date, '%Y-%m-%d').date()       # converting str -> datetime -> date
        today = datetime.today().date()                         
        return (today - date).days

    except (ValueError, TypeError):
        print('Incorrect input format! Expecting string of following format: \'YYYY-mm-dd\'')
        return 
    