from numbers_parser import Document
import pandas as pd

INPUT_FILE = "Input File Here.xlsx"
OUTPUT_FILE = "Output File Here.xlsx"

# Read input file based on extension - just in case you use numbers
if INPUT_FILE.endswith('.numbers'):
    doc = Document(INPUT_FILE)
    sheet = doc.sheets[0]
    table = sheet.tables[0]
    rows = list(table.iter_rows())
    headers = [cell.value for cell in rows[0]]
    data = []
    for row in rows[1:]:
        vals = [cell.value for cell in row]
        if any(v is not None for v in vals):
            data.append(vals)
    df = pd.DataFrame(data, columns=headers)
else:
    df = pd.read_excel(INPUT_FILE)
    headers = df.columns.tolist()

# Explode inventors only
other_cols = [c for c in headers if c != 'Inventors']

exploded_rows = []
for _, row in df.iterrows():
    raw = row['Inventors']
    if pd.isna(raw) or str(raw).strip() == '':
        inventors = ['']
    else:
        inventors = [x.strip() for x in str(raw).split(',')]

    for inventor in inventors:
        new_row = {col: row[col] for col in other_cols}
        new_row['Inventors'] = inventor
        exploded_rows.append(new_row)

result_df = pd.DataFrame(exploded_rows, columns=headers)
result_df.to_excel(OUTPUT_FILE, index=False)
print(f"Done! {len(result_df)} rows written to {OUTPUT_FILE}")