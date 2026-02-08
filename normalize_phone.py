from re import sub

def normalize_phone(phone_number = str, *args, **kwargs) -> str:        # phone_number = str, args and kwargs are to prevent TypeError when either none or >1 arguments are passed 

    try:
        phone_number = sub('\D', '', phone_number)                      # removing everything except for numbers

        if not phone_number.startswith('38'):                           # adding +38 if ther is none
            return f'+38{phone_number}'
        return f'+{phone_number}'                                       # adding + if 38 is already present
    
    except (ValueError, TypeError):
        print('Incorrect input format! Expecting string of following format: \'+0123456789\'')
        return
