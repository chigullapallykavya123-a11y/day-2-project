def normalize_year(year):
    y_str = str(year).strip()
    y_int = int(y_str)
    if len(y_str) == 4:
        return y_int
    if len(y_str) <= 2:
        return 2000 + y_int if y_int < 25 else 1900 + y_int
    return y_int

def normalize_ticker(ticker):
    return str(ticker).strip().upper().rstrip('.')