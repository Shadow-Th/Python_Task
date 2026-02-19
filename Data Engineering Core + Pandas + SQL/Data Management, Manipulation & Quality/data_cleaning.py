import pandas as pd
import os

def clean_sales_data(input_file, output_file):
    df = pd.read_csv(input_file)
    print(f"Original Data:\n{df.head()}\n")
    df = df.dropna()
    df = df.rename(columns={
        'OrderID': 'Order_ID',
        'Amount': 'Transaction_Amount'
    })
    df = df[df['Transaction_Amount'] > 50]
    df = df.sort_values(by='Transaction_Amount', ascending=False)
    df.to_csv(output_file, index=False)
    print(f"saved to {output_file}")
    
if __name__ == "__main__":
    source = "files/sales_0.csv"
    target = "files/cleaned_sales_report.csv"
    
    if os.path.exists(source):
        clean_sales_data(source, target)
    else:
        print("Error .")