from random import sample

def get_numbers_ticket(min = 0, max = 0, quantity = int, *args, **kwargs) -> int:     # min, max = 0; quantity = int, args and kwargs are to prevent TypeError when either none or >3 arguments are passed
        
    if min < 1 or max > 1000:
        return []
    
    try:
        return sorted(sample(range(min, max + 1), quantity))                           # using random.sample on 'min'-'max' range, 'quantity'-times and then sorting it

    except (ValueError, TypeError):
        print('Incorrect input format! Expecting following format: int, int, int')
        return []
