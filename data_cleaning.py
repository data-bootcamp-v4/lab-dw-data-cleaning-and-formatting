import pandas as pd


def clean_column_names(df):
    """Lower case, '_' instead of spaces, 'st' -> 'state'."""
    df.columns = df.columns.str.lower().str.replace(" ", "_")
    df = df.rename(columns={"st": "state"})
    return df


def clean_invalid_values(df):
    """Standardize gender, state, education, customer lifetime value and vehicle class."""
    df["gender"] = df["gender"].replace({"Male": "M", "female": "F", "Femal": "F"})
    df["state"] = df["state"].replace({"AZ": "Arizona", "Cali": "California", "WA": "Washington"})
    df["education"] = df["education"].replace("Bachelors", "Bachelor")
    df["customer_lifetime_value"] = df["customer_lifetime_value"].str.replace("%", "")
    df["vehicle_class"] = df["vehicle_class"].replace(
        {"Sports Car": "Luxury", "Luxury SUV": "Luxury", "Luxury Car": "Luxury"})
    return df


def format_data_types(df):
    """Customer lifetime value -> float; '1/0/00' -> 0 for open complaints."""
    df["customer_lifetime_value"] = df["customer_lifetime_value"].astype(float)
    df["number_of_open_complaints"] = df["number_of_open_complaints"].str.split("/").str[1]
    df["number_of_open_complaints"] = pd.to_numeric(df["number_of_open_complaints"])
    return df


def handle_null_values(df):
    """Drop empty rows, fill gender with the mode and CLV with the median, numbers -> int."""
    df = df.dropna(how="all").copy()
    df["gender"] = df["gender"].fillna(df["gender"].mode()[0])
    df["customer_lifetime_value"] = df["customer_lifetime_value"].fillna(df["customer_lifetime_value"].median())
    numeric_columns = ["customer_lifetime_value", "income", "monthly_premium_auto",
                       "number_of_open_complaints", "total_claim_amount"]
    df[numeric_columns] = df[numeric_columns].astype(int)
    return df


def handle_duplicates(df):
    """Drop duplicated rows and reset the index."""
    df = df.drop_duplicates(keep="first")
    df = df.reset_index(drop=True)
    return df


def main(url):
    """Run all cleaning steps one after another."""
    df = pd.read_csv(url)
    df = clean_column_names(df)
    df = clean_invalid_values(df)
    df = format_data_types(df)
    df = handle_null_values(df)
    df = handle_duplicates(df)
    return df
