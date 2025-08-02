import pandas as pd

EMPLOYEE_CSV_PATH = "data/Employee_List.csv"

def get_all_employee_names() -> list:
    df = pd.read_csv(EMPLOYEE_CSV_PATH)
    df.columns = df.columns.str.strip()
    return sorted(df['Employee Name'].dropna().unique().tolist())

def get_employee_metadata(name: str) -> dict:
    df = pd.read_csv(EMPLOYEE_CSV_PATH)
    df.columns = df.columns.str.strip()
    match = df[df['Employee Name'].str.lower() == name.lower()]
    
    if match.empty:
        raise ValueError(f"No employee found with name: {name}")
    
    return match.iloc[0].to_dict()
