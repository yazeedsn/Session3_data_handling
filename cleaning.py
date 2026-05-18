import pandas as pd


researhers_df = pd.read_csv("data/researchers.csv")
publications_df = pd.read_json("data/publications.json")
funding_df = pd.read_excel("data/funding.xlsx")

# DATA Exploration Code
print("="*100)
print("Exploring researchers data")
print(researhers_df.shape, end="\n\n")
print(researhers_df.head(), end="\n\n")
print(researhers_df.dtypes, end="\n\n")
print(researhers_df.describe(), end="\n\n")
print(researhers_df.isnull().sum(), end="\n\n")
print(researhers_df.info(), end="\n\n")

print("="*100)
print("Exploring publication data", end="\n\n")
print(publications_df.shape, end="\n\n")
print(publications_df.head(), end="\n\n")
print(publications_df.dtypes, end="\n\n")
print(publications_df.describe(), end="\n\n")
print(publications_df.isnull().sum(), end="\n\n")
print(publications_df.info(), end="\n\n")

print("="*100)
print("Exploring funding data", end="\n\n")
print(funding_df.shape, end="\n\n")
print(funding_df.head(), end="\n\n")
print(funding_df.dtypes, end="\n\n")
print(funding_df.describe(), end="\n\n")
print(funding_df.isnull().sum(), end="\n\n")
print(funding_df.info(), end="\n\n")

#researchers data cleaning
temp_df = researhers_df[(researhers_df['is_active']) & (researhers_df['h_index'] > 15)]
temp_df = temp_df.sort_values('joined_year', ascending=True)
temp_df = temp_df['last_name'].str.get(0)
print(''.join(list(temp_df.values)))

#papers data cleaning
temp_df = publications_df.groupby('citations').sum()
temp_df = temp_df.sort_values('citations', ascending=False).head(1)
title = temp_df['title'].values[0]
print(title)

#funding data cleaning
temp_df = funding_df.dropna()
temp_df = temp_df[temp_df['amount_cad'] >= 0]
total_funds = temp_df['amount_cad'].sum()
print(total_funds)