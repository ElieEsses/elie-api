import pandas as pd
import streamlit as st

df = pd.read_csv("dev/import_notion_books/notion_books_transformed.csv")

if "i" not in st.session_state:
    st.session_state.i = 0

book = df.iloc[st.session_state.i]

if book["status"] == "finished":
    df.iloc[[st.session_state.i]].to_csv(
        "dev/import_notion_books/notion_books_filtered.csv",
        mode="a",
        header=False,
        index=False,
    )
    st.session_state.i += 1
    st.rerun()

st.title(book["title"])
st.write(book["authors"])
st.write(book["status"])
st.write(st.session_state.i + 1, "of", len(df))

if st.button("Delete"):
    st.session_state.i += 1
    st.rerun()

if st.button("Keep"):
    df.iloc[[st.session_state.i]].to_csv(
        "dev/import_notion_books/notion_books_filtered.csv",
        mode="a",
        header=False,
        index=False,
    )
    st.session_state.i += 1
    st.rerun()
