console.log("🎬 JS Loaded Successfully");

const searchBtn = document.getElementById("searchBtn");
const searchInput = document.getElementById("searchInput");
const movieGrid = document.getElementById("movieGrid");
const recommendations = document.getElementById("recommendations");

// Search button click
if (searchBtn) {
  searchBtn.addEventListener("click", () => {
    const query = searchInput.value.trim();
    if (query) {
      fetchMovies(query);
    } else {
      alert("Please enter a movie name.");
    }
  });
}

// Press Enter to search
if (searchInput) {
  searchInput.addEventListener("keypress", (e) => {
    if (e.key === "Enter") {
      const query = searchInput.value.trim();
      if (query) {
        fetchMovies(query);
      } else {
        alert("Please enter a movie name.");
      }
    }
  });
}

function fetchMovies(query) {
  console.log("Fetching movies for:", query);
  movieGrid.innerHTML = `<p style="color:white;">Loading...</p>`;
  recommendations.classList.add("active");

  fetch(`/api/recommend/?movie=${encodeURIComponent(query)}`)
    .then((response) => {
      console.log("Response status:", response.status);
      return response.json();
    })
    .then((data) => {
      console.log("API data:", data);
      if (data.error) {
        movieGrid.innerHTML = `<p style="color:red;">${data.error}</p>`;
      } else {
        displayMovies(data);
      }
    })
    .catch((error) => {
      console.error("Error fetching data:", error);
      movieGrid.innerHTML = `<p style="color:red;">Failed to fetch data</p>`;
    });
}

function displayMovies(movies) {
  movieGrid.innerHTML = "";

  if (!movies.length) {
    movieGrid.innerHTML = `<p style="color:orange;">No recommendations found.</p>`;
    return;
  }

  movies = movies.slice(0, 8); // ✅ show top 8 only

  movies.forEach((movie, index) => {
    console.log(`Rendering movie ${index + 1}:`, movie); // Debugging log

    // Safely read each key
    const title = movie["Title"] || "Unknown Title";
    const genre = movie["Genre"] || "N/A";
    const rating = movie["IMDb_Rating"] !== undefined ? movie["IMDb_Rating"] : "N/A";
    const metascore = movie["MetaScore"] !== undefined ? movie["MetaScore"] : "N/A";
    const duration = movie["Duration_minutes"] !== undefined ? movie["Duration_minutes"] : "?";

    const posterRaw = movie["Poster_src"] || movie["Poster-src"] || "";
    const isValidPoster = posterRaw.startsWith("http") && posterRaw.length > 10;
    const poster = isValidPoster ? posterRaw : "https://via.placeholder.com/180x270?text=No+Image";
    

    const card = document.createElement("div");
    card.className = "movie-card";

    card.innerHTML = `
      <div class="movie-poster">
        <img src="${poster}" alt="${title} Poster" loading="lazy">
      </div>
      <div class="movie-info">
        <div class="movie-title">${title}</div>
        <div class="movie-genre">🎭 ${genre}</div>
        <div class="movie-rating">⭐ ${rating}</div>
        <div class="movie-duration">🕒 ${duration} mins</div>
        <div class="movie-score">💯 MetaScore: ${metascore}</div>
      </div>
    `;
    movieGrid.appendChild(card);
  });
}