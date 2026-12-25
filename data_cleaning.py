import pandas as pd

def clean_columns(df):
    df.columns = df.columns.str.lower().str.replace(' ', '_')
    return df.rename(columns={'st': 'state'})

def clean_values_and_types(df):
    df = df.replace({
        'gender': {'Femal': 'F', 'female': 'F', 'Male': 'M'},
        'state': {'AZ': 'Arizona', 'Cali': 'California', 'WA': 'Washington'},
        'education': {'Bachelors': 'Bachelor'},
        'vehicle_class': {'Sports Car': 'Luxury', 'Luxury SUV': 'Luxury', 'Luxury': 'Luxury'}


    })
    df['customer_lifetime_value'] = pd.to_numeric(
        df['customer_lifetime_value'].astype(str).str.replace('%', ''),
        errors='coerce'
    )
    df['number_of_open_complaints'] = pd.to_numeric(
        df['number_of_open_complaints'].astype(str).str.split('/').str[1],
        errors='coerce'
    )
    return df
    

def clean_nulls_and_duplicates(df):
        df = df.dropna(how='all').copy()

        num_cols = df.select_dtypes(include='number').columns
        cat_cols = df.select_dtypes(exclude='number').columns

        df[num_cols] = df[num_cols].fillna(df[num_cols].median()).astype(int)
        for col in cat_cols:
            df[col] = df[col].fillna(df[col].mode()[0])

        return df.drop_duplicates().reset_index(drop=True)

def main_clean(url):
    return (
        pd.read_csv(url)
        .pipe(clean_columns)
        .pipe(clean_values_and_types)
        .pipe(clean_nulls_and_duplicates)
    )