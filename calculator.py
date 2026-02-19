def calculate_simple_interest(principal, rate, time)-> float:
    if principal < 0 or rate < 0 or time < 0 :
        raise  ValueError("Аргументы должны быть неотрицательными")
    return principal * rate * time / 100
calculate_simple_interest()

def calculate_compound_interest(principal, rate, time, n=1):
    if not isinstance(n, int) or n <= 0:
        raise ValueError
    return principal * (1 + rate/(100*n))**(n*time)
calculate_compound_interest()