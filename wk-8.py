import pandas as pd

df = pd.read_csv('metadata.csv', low_memory=False)
print(df.head())
print(df.shape)
print(df.info())


print(df.isnull().sum())
print(df.describe())


# Drop columns with too many missing values
df = df.drop(columns=['pmcid', 'doi'])  # example, depends on dataset

# Fill missing abstracts with empty strings
df['abstract'] = df['abstract'].fillna('')

# Fill missing publication date with a placeholder if needed
df['publish_time'] = df['publish_time'].fillna('1900-01-01')


# Convert to datetime
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')

# Extract year
df['publish_year'] = df['publish_time'].dt.year

# Abstract word count
df['abstract_word_count'] = df['abstract'].apply(lambda x: len(x.split()))


year_counts = df['publish_year'].value_counts().sort_index()
print(year_counts)

top_journals = df['journal'].value_counts().head(10)
print(top_journals)

from collections import Counter
import re

titles = ' '.join(df['title'].dropna()).lower()
words = re.findall(r'\w+', titles)
word_freq = Counter(words)
print(word_freq.most_common(20))


import matplotlib.pyplot as plt

# Publications by year
plt.bar(year_counts.index, year_counts.values)
plt.title('Publications by Year')
plt.savefig('publications_by_year.png')

# Top journals
plt.bar(top_journals.index, top_journals.values)
plt.xticks(rotation=45, ha='right')
plt.title('Top Journals')
plt.savefig('top_journals.png')

# Word cloud
from wordcloud import WordCloud
wordcloud = WordCloud(width=800, height=400, background_color='white').generate_from_frequencies(word_freq)
plt.figure(figsize=(10, 5))
plt.imshow(wordcloud, interpolation='bilinear')
plt.axis('off')
plt.title('Word Cloud of Paper Titles')
plt.savefig('word_cloud.png')

# Distribution by source
source_counts = df['source_x'].value_counts()
plt.figure()
plt.bar(source_counts.index, source_counts.values)
plt.xticks(rotation=45, ha='right')
plt.title('Paper Counts by Source')
plt.savefig('source_distribution.png')

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

st.title("CORD-19 Data Explorer")
st.write("Simple exploration of COVID-19 research papers")

# Load data
df = pd.read_csv('metadata.csv', low_memory=False)
df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')
df['publish_year'] = df['publish_time'].dt.year

# Interactive slider
year_range = st.slider("Select year range", 2019, 2025, (2020, 2021))
filtered = df[(df['publish_year'] >= year_range[0]) & (df['publish_year'] <= year_range[1])]

# Plot publications by year
year_counts = filtered['publish_year'].value_counts().sort_index()
st.bar_chart(year_counts)

# Top journals for filtered
top_journals = filtered['journal'].value_counts().head(10)
st.bar_chart(top_journals)

# Word cloud for filtered titles
titles_filtered = ' '.join(filtered['title'].dropna()).lower()
words_filtered = re.findall(r'\w+', titles_filtered)
word_freq_filtered = Counter(words_filtered)
wordcloud_filtered = WordCloud(width=800, height=400, background_color='white').generate_from_frequencies(word_freq_filtered)
st.image(wordcloud_filtered.to_array())

# Source distribution for filtered
source_counts_filtered = filtered['source_x'].value_counts()
st.bar_chart(source_counts_filtered)

# Show a sample
st.write(filtered.sample(5))
