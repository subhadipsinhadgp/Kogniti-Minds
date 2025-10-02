import pandas as pd
import re

def validate_email(email):
    
    if pd.isna(email):  
        return False
    
    regex = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(regex, str(email)) is not None

def clean_leads_data(input_csv_path, output_csv_path, email_column_name='email'):
    
    try:
        df = pd.read_csv(input_csv_path)
    except FileNotFoundError:
        print(f"Error: The file '{input_csv_path}' was not found.")
        return

    # 1. Validate email addresses
    if email_column_name in df.columns:
        df['is_valid_email'] = df[email_column_name].apply(validate_email)
        # Optionally, remove rows with invalid emails
        df = df[df['is_valid_email']].drop(columns=['is_valid_email'])
    else:
        print(f"Warning: Email column '{email_column_name}' not found in the CSV. Skipping email validation.")

    # 2. Remove duplicate entries based on all columns
    initial_rows = len(df)
    df.drop_duplicates(inplace=True)
    duplicates_removed = initial_rows - len(df)
    if duplicates_removed > 0:
        print(f"Removed {duplicates_removed} duplicate row(s).")

    # 3. Save cleaned data
    df.to_csv(output_csv_path, index=False)
    print(f"Cleaned data saved to '{output_csv_path}'.")

if __name__ == "__main__":
    input_file = "company_leads.csv"  # Replace with your input CSV file name
    output_file = "clean_customers.csv"
    email_col = "Email"  # Replace with the actual email column name in your CSV

    # Example usage:
    # Create a dummy CSV for testing if it doesn't exist
    try:
        with open(input_file, 'x') as f:
            f.write("Name,Email,Company\n")
            f.write("John Doe,john.doe@example.com,ABC Corp\n")
            f.write("Jane Smith,jane.smith@example.com,XYZ Inc\n")
            f.write("John Doe,john.doe@example.com,ABC Corp\n") # Duplicate
            f.write("Peter Jones,invalid-email,PQR Ltd\n") # Invalid email
            f.write("Alice Brown,alice.brown@example.com,LMN Co\n")
            f.write("Bob White,,Acme Inc\n") # Missing email
    except FileExistsError:
        pass # File already exists, proceed with cleaning

    clean_leads_data(input_file, output_file, email_column_name=email_col)