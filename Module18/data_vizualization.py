import pandas as pd
import streamlit as st
import plotly.express as px

books_bf = pd.read_csv('bestsellers_with_categories_2022_03_27.csv')

st.title("Bestselling Books Analysis")
st.write("This app analyzes th Amazon Top Selling books from 2009 - 2022")

st.subheader("Summary Statistics")
total_books = books_bf.shape[0]
unique_titles = books_bf['Name'].nunique()
average_rating = books_bf['User Rating'].mean()
average_price = books_bf['Price'].mean()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Books", total_books)
col2.metric("Unique Titles", unique_titles)
col3.metric("Average Rating", f"{average_rating:.2f}")
col4.metric("Average Price", f"${average_price:.2f}")

st.subheader("Dataset Preview")
st.write(books_bf.head())

col1, col2 = st.columns(2)

with col1:
    st.subheader("Top 10 Book Titles")
    top_titles = books_bf['Name'].value_counts().head(10)
    st.bar_chart(top_titles)

with col2:
    st.subheader("Top 10 Authors")
    top_authors = books_bf['Author'].value_counts().head(10)
    st.bar_chart(top_authors)

st.subheader("Genre Distribution")
fig = px.pie(books_bf, names='Genre', title='Most Liked Genre (2009-2022)', color='Genre')
color_discrete_sequence = px.colors.sequential.Plasma

st.plotly_chart(fig)

st.subheader("Number of Fiction vs Non-Fiction Books over the Years")
size = books_bf.groupby(['Year', 'Genre']).size().reset_index(name='Counts')
fig = px.bar(size, x='Year', y='Counts', color='Genre', title='Fiction vs Non-Fiction',
             color_discrete_sequence=px.colors.sequential.Plasma, barmode='group')
st.plotly_chart(fig)

st.subheader("Filter Data by Genre")
genre_filter = st.selectbox("Select Genre", books_bf['Genre'].unique())
filtered_df = books_bf[books_bf['Genre'] == genre_filter]
st.write(filtered_df)