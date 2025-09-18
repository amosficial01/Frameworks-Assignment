
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud


@st.cache_data
def load_and_clean_data(file_path):
    df = pd.read_csv(file_path)
    cleaned_df = df.copy()
    cleaned_df.dropna(subset=['title', 'publish_time'], inplace=True)
    cleaned_df['publish_time'] = pd.to_datetime(cleaned_df['publish_time'], errors='coerce')
    cleaned_df.dropna(subset=['publish_time'], inplace=True)
    cleaned_df['year'] = cleaned_df['publish_time'].dt.year
    cleaned_df['journal'].fillna('Unknown Journal', inplace=True)
    return cleaned_df

# Load the dataset
df_app = load_and_clean_data('metadata.csv')

# --- Streamlit App Layout ---
st.title("CORD-19 Research Data Explorer 📄")
st.write("An interactive dashboard to explore key insights from the COVID-19 research dataset.")

# Sidebar for interactive filters
st.sidebar.header("Filter Data")
min_year, max_year = int(df_app['year'].min()), int(df_app['year'].max())
year_range = st.sidebar.slider(
    "Select Publication Year Range",
    min_year,
    max_year,
    (min_year, max_year)
)

# Filter the DataFrame based on the selected year range
filtered_df = df_app[(df_app['year'] >= year_range[0]) & (df_app['year'] <= year_range[1])]
st.sidebar.markdown(f"**Total papers in selected range:** {len(filtered_df):,}")

# Main Content: Display plots and data
st.header("Publications Over Time")
papers_by_year = filtered_df['year'].value_counts().sort_index()
fig1, ax1 = plt.subplots(figsize=(10, 6))
papers_by_year.plot(kind='bar', ax=ax1, color='darkorange')
ax1.set_title('Number of Publications Over Time')
ax1.set_xlabel('Year')
ax1.set_ylabel('Number of Papers')
st.pyplot(fig1)

st.header("Top Publishing Journals")
top_journals = filtered_df['journal'].value_counts().head(10)
fig2, ax2 = plt.subplots(figsize=(12, 7))
sns.barplot(x=top_journals.values, y=top_journals.index, ax=ax2, palette='rocket')
ax2.set_title('Top 10 Journals Publishing Research')
ax2.set_xlabel('Number of Papers')
ax2.set_ylabel('Journal')
st.pyplot(fig2)

st.header("Dataset Sample")
num_rows = st.slider("Number of rows to display", 5, 50, 10)
st.write(f"Showing a sample of the first {num_rows} papers from the filtered data.")
st.dataframe(filtered_df[['title', 'authors', 'journal', 'year']].head(num_rows))