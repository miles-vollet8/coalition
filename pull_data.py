import pandas as pd

#data found at https://v-dem.net/data/the-v-dem-dataset/
#use Country-Year: V-Dem Full+Others
#drop into data folder as dataset.csv

usecols = [
        "country_name","country_text_id","year",
    "v2elembaut","v2psoppaut","v2psbars",
    "v2x_ex_hereditary","v2x_ex_military","v2x_ex_party"
]
x1, x2, x3, x4 = "v2elembaut","v2psoppaut","v2psbars", 'succ_open'
#x1 independence the country's election authority is from gov control
#x2 measure of opposition party autonomy
#x3 how difficult is it to start new political parties
#x4 how open leader succession is

#df = pd.read_csv("data/dataset.csv", usecols=usecols)
def clean_data(df):

    

    df["succ_closed"] = df[["v2x_ex_hereditary","v2x_ex_military","v2x_ex_party"]].max(axis=1) #determine succession weighting
    df["succ_open"] = 1 - df["succ_closed"]



    for col in [x1, x2, x3]:#fill na values with first percentile
        p1 = df[col].quantile(0.01, interpolation="nearest")
        df[col] = df[col].fillna(p1)
    return df

def aggregate_weights(df):
    
    for col in [x1, x2, x3, x4]: #normalize components
        mu = df[col].mean(skipna=True)
        sd = df[col].std(skipna=True, ddof=0)
        df[f"z_{col}"] = (df[col] - mu) / sd

    df['raw_weight'] = df[[f"z_{x1}", f"z_{x2}", f"z_{x3}", f"z_{x4}"]].mean(axis=1)

    wmin, wmax = df['raw_weight'].min(), df['raw_weight'].max()

    df['weights'] = (df["raw_weight"] - wmin) / (wmax - wmin)
    return df

def readable(df):#better naming conventions
    df = df.rename(columns={'z_v2elembaut':'election_independence', 'z_v2psoppaut':'opposition_autonomy', 'z_v2psbars':'create_new_parties', 'z_succ_open':'succession', 'weights':'coalition_score', 'country_text_id':'country_id'})

    df = df[['country_name', 'country_id','year','election_independence', 'opposition_autonomy', 'create_new_parties', 'succession', 'coalition_score']]
    return df


def pull_data(path='data/dataset.csv'):
    df = pd.read_csv(path, usecols=usecols)
    df = clean_data(df)
    df = aggregate_weights(df)
    return readable(df)


df = pull_data()
df.to_csv('clean_data.csv')