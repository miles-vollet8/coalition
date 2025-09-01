import pandas as pd

PATH = 'clean_data.csv'

def pull_country_list():
    df = pd.read_csv(PATH)
    unique = df[['country_name', 'country_id']].drop_duplicates()
    unique.reset_index(drop=True, inplace=True)
    return unique

def find_country_id_by_name(name):
    df = pull_country_list()
    result = df.loc[df['country_name'] == name, 'country_id']
    return result.iloc[0] if not result.empty else None

def find_country_name_by_id(name):
    df = pull_country_list()
    result = df.loc[df['country_id'] == name, 'country_name']
    return result.iloc[0] if not result.empty else None

# df = pull_country_list()
# for row in df['country_name']:
#     print(row)

print(find_country_id_by_name('Ukraine'))
