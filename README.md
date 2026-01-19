# 🎬 Movie Recommendation System

<img width="797" height="489" alt="image" src="https://github.com/user-attachments/assets/3541b16b-2175-47b0-9d30-1683e532997d" />

A **content-based movie recommendation system** built using Python that suggests movies similar to a selected movie. The system uses **cosine similarity** to find and recommend the top 5 related movies and displays movie posters using the **TMDB API** through a clean **Streamlit** interface.

---

## 📌 Features

* Content-based movie recommendations
* Top 5 similar movie suggestions
* Cosine similarity for recommendation logic
* Interactive Streamlit web interface
* Movie poster integration using TMDB API

---

## 🛠️ Tech Stack

* **Python**
* **Pandas & NumPy** – Data processing
* **Scikit-learn** – Machine learning & similarity calculation
* **Streamlit** – Web application
* **TMDB API** – Movie poster fetching

---

## ⚙️ How It Works

1. Movie dataset is loaded and preprocessed using Pandas
2. Important movie features are combined
3. **Cosine similarity** is calculated between all movies
4. Based on the selected movie, the system recommends **top 5 similar movies**
5. Movie posters are fetched dynamically using the TMDB API

---

## 🚀 Installation & Setup

```bash
# Clone the repository
git clone https://github.com/Abhishek10075/movie-recommenations-system.git

# Navigate to project directory
cd movie-recommendation-system

# Install dependencies
pip install -r requirements.txt

# Run the application
streamlit run app.py
```

---

## 📌 Usage

* Select a movie from the dropdown menu
* Click on the **Recommend** button
* View recommended movies with posters

---

## 📈 Future Enhancements

* Add collaborative filtering
* Improve recommendations using NLP
* Deploy the application online

---

## 👤 Author

**Abhishek Nishad**

---

⭐ If you like this project, give it a star on GitHub!
