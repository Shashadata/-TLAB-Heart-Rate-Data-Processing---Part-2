def clean_heartrate_data(data: list) -> tuple:
    """
    Clean raw heart-rate data by removing malformed or impossible values.
    loop over the data
    if not valid, creat a new list
    
    clean_data = []
    missing valuses = []
    
    for item in data:
        if CONDITTION:
           clean_data.append(item)
        else:
             miss_value.append(item)
    return (clean_data, missing values)
    """
    clean_data = []
    miss_values = []
        
    for item in data:
        value_str = str(item).strip()
        if value_str.isdigit():
           hr_value = int(value_str)
           clean_data.append(hr_value)
        else:
            miss_values.append(item)
    return (clean_data, miss_values)
    