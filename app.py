
import streamlit as st
from backend import new_df, recommend

st.set_page_config(
    page_title="Book Recommendation System",
    page_icon="📚",
    layout="centered"
)

st.title("📚 Book Recommendation System")
st.write("Select a book and discover five books with similar content.")

option = st.selectbox("Select Book",new_df["title"].values,index=None,placeholder="Choose a book...")

if st.button("Recommend"):

    if option is None:
        st.warning("Please select a book first.")

    else:
        st.write(f"Recommendations for **{option}** are")

        recommendations = recommend(option)

        if recommendations:
            for i in recommendations:
                st.write(i)

        else:
            st.write("No recommendations were found for this book, please try another book.")
