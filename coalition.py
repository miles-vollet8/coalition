import pandas as pd
#import plotly.express as px
import plotly.graph_objects as go
import matplotlib.pyplot as plt
import regions
plt.style.use('seaborn-v0_8')
PATH = 'clean_data.csv'


def plot_single_country_coalition(id, start_year=1900):
    df = pd.read_csv(PATH)
    filtered = df.loc[(df['country_id']== id) & (df['year']>=start_year)]
    fig, ax = plt.subplots(figsize=(7,4))
    ax.plot(filtered['year'], filtered['coalition_score'],
            marker='o', linewidth=2.2, markersize=5
            )
    ax.set_title(f"{filtered.iloc[0]['country_name']} Coalition Score", fontsize=14, pad=12)
    ax.set_xlabel("Year")
    ax.set_ylabel("Coalition Score")
    ax.set_ylim(0, 1)

    ax.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()
    


def plot_country_list_coalition_scores(country_id_list:list, start_year=1900):
    df = pd.read_csv(PATH)
    filtered = df[df['country_id'].isin(country_id_list)]
    filtered = filtered[filtered['year'] >= start_year]
    plt.style.use("seaborn-v0_8")
    fig, ax = plt.subplots(figsize=(8,5))

    for cid in country_id_list:
        sub = filtered[filtered['country_id'] == cid].sort_values("year")
        if sub.empty:
            continue
        ax.plot(
            sub['year'], sub['coalition_score'],
            marker='o', linewidth=2.2, markersize=5,
            label=str(cid)
        )

    ax.set_title("Coalition Scores by Country", fontsize=14, pad=12)
    ax.set_xlabel("Year")
    ax.set_ylabel("Coalition Score")
    ax.set_ylim(0, 1)   # keep scale fixed between 0–1
    ax.legend(title="Country ID", ncol=2)
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()

def plot_country_list_coalition_scores_by_name(country_id_list:list, start_year=1900):
    df = pd.read_csv(PATH)
    filtered = df[df['country_name'].isin(country_id_list)]
    filtered = filtered[filtered['year'] >= start_year]
    plt.style.use("seaborn-v0_8")
    fig, ax = plt.subplots(figsize=(8,5))

    for cid in country_id_list:
        sub = filtered[filtered['country_name'] == cid].sort_values("year")
        if sub.empty:
            continue
        ax.plot(
            sub['year'], sub['coalition_score'],
            marker='o', linewidth=2.2, markersize=5,
            label=str(cid)
        )

    ax.set_title("Coalition Scores by Country", fontsize=14, pad=12)
    ax.set_xlabel("Year")
    ax.set_ylabel("Coalition Score")
    ax.set_ylim(0, 1)   # keep scale fixed between 0–1
    ax.legend(title="Country ID", ncol=2)
    ax.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.show()

plot_single_country_coalition('IRN')
#plot_country_list_coalition_scores_by_name(regions.europe)




