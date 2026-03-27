def average(data: list) -> float:
    """
    Calculate average of a list of integers using a for-loop. Assumes data is clean.
    """
    if not data:
        return 0
    
    total = sum(data)
    average = total / len(data)
    return float(average)



def median(data: list) -> float:
    """
    """

    sorted_data = sorted(data)
    n = len(sorted_data)
    median = n // 2

    if n % 2 == 0:
        return (sorted_data[median - 1] + sorted_data[median]) / 2
    else:
        return float(sorted_data[median])
   



def range(data: list) -> float:
    """
    """

    max = data[0]
    min = data[0]

    for value in data:
        if value > max:
           max = value
        if value < min:
            min = value
    range = max - min
    return float(range)
    


def rolling_avg(data: list, k: int) -> float:
    """
    CHALLENGE FUNCTION (Optional)
    """
 
    pass
