import streamlit as st
import pickle

# Page Settings
st.set_page_config(page_title="Book Recommender", page_icon="📚")

st.title("📚 Book Recommendation System")
st.write("Find books similar to your favorite book using NLP.")

# Load Data
books = pickle.load(open("books.pkl", "rb"))
similarity = pickle.load(open("similarity.pkl", "rb"))

# Book List
book_list = books["title"].tolist()

selected_book = st.selectbox("Select a Book", book_list)

# Recommendation Function
def recommend(book):
    index = books[books["title"] == book].index[0]
    distances = similarity[index]

    recommended = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    return recommended

# Button
if st.button("📖 Recommend Books"):

    recommendations = recommend(selected_book)

    st.subheader("Recommended Books")

    for book in recommendations:

        idx = book[0]

        st.markdown("---")
        st.write(f"### 📚 {books.iloc[idx]['title']}")
        st.write(f"**✍ Author:** {books.iloc[idx]['authors']}")
        st.write(f"**🏢 Publisher:** {books.iloc[idx]['publisher']}")
        st.write(f"**⭐ Rating:** {books.iloc[idx]['average_rating']}")

st.markdown("---")
st.caption("Made with ❤️ using Streamlit & NLP")
