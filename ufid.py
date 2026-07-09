import pandas as pd

UFID_FILE = "File consisting of UF Inventors + their UFID.xlsx"      
INPUT_FILE = "File of inventors name, each row is their technology + name.xlsx"
OUTPUT_FILE = "Output File.xlsx"

# Build dictionaries from lookup file
# Convert "Ozrazgat Baslanti, Tezcan" -> "Tezcan Ozrazgat Baslanti"
def from_scientific(name):
    if pd.isna(name):
        return ''
    parts = str(name).split(',', 1)
    if len(parts) == 2:
        return f"{parts[1].strip()} {parts[0].strip()}"
    return str(name).strip()

lookup_df = pd.read_excel(UFID_FILE)
ufid_dict = {}
company_dict = {}
dept_dict = {}

for _, row in lookup_df.iterrows():
    name = from_scientific(row.iloc[0])
    #The UFID File will sometimes consist of necessary metadata, for example Company Name and Client/Department here. Feel free to edit/omit them if needed
    ufid_dict[name] = row['Specialty']
    company_dict[name] = row['Company Name']
    dept_dict[name] = row['Client/Department']

# Read the exploded file and fill columns
df = pd.read_excel(INPUT_FILE)

for col in ['Inventor UFID', 'Company Name', 'Client/Department']:
    if col not in df.columns:
        df[col] = ''

def lookup(d, name):
    if pd.isna(name):
        return ''
    return d.get(str(name).strip(), '')
#Since I wanted to also know about the Company Name and Client/Department, I kept them here
df['Inventor UFID']      = df['Inventors'].apply(lambda n: lookup(ufid_dict, n))
df['Company Name']       = df['Inventors'].apply(lambda n: lookup(company_dict, n))
df['Client/Department']  = df['Inventors'].apply(lambda n: lookup(dept_dict, n))

df.to_excel(OUTPUT_FILE, index=False)
print(f"Done! Written to {OUTPUT_FILE}")