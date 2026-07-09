#After matching UFIDs, use this script to see how many unique inventors UFID we found
#As well as how many inventors are missing their UFIDs
import pandas as pd

INPUT_FILE = "File with each inventor + technology + ufid here.xlsx"

df = pd.read_excel(INPUT_FILE)
missing = df[df['Inventor UFID'].isna() | (df['Inventor UFID'] == '')]
unique_missing = missing.drop_duplicates(subset=['Inventors'])

print(f"Total inventors: {df['Inventors'].nunique()}")
print(f"Missing UFID: {len(unique_missing)}")
