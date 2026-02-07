
## **🏋️‍♂️ OpenSource Workout Tracker**

A modern, high-performance workout tracking web application built with **Python**, **Django**, and **PostgreSQL**. This app allows users to log complex workouts with dynamic sets, analyze volume growth by muscle group, and track Personal Records (PRs).

## **✨ Features**

* **Dynamic Set Logging:** Add as many sets, reps, and weights as needed for any movement.  
* **Muscle Group Analytics:** Real-time dashboards visualizing total volume using **Pandas** and **Plotly**.  
* **PR Tracker:** Automated notifications when you hit a new all-time high for any exercise.  
* **Modern Dev Tooling:** Fast dependency management and environment isolation using **uv**.  
* **Dockerized:** Ready for local development and cloud deployment.

---

**🚀 Quick Start (Docker)**

The fastest way to get started is using Docker Compose.

1. **Clone the repo:**  
   Bash  
   git clone https://github.com/yourusername/workout\_tracker.git  
   cd workout\_tracker

2. **Start the environment:**  
   Bash  
   docker-compose up \-d

3. **Run migrations and create a user:**  
   Bash  
   docker-compose exec web python manage.py migrate  
   docker-compose exec web python manage.py createsuperuser

4. **Access the app:** Open http://localhost:8000

 ---

**🛠 Manual Setup (Local Dev)**

If you prefer to run it outside of Docker:

1. **Install uv**: curl \-LsSf https://astral.sh/uv/install.sh | sh  
2. **Sync dependencies**: uv sync  
3. **Configure .env**: Create a .env file based on the template below:  
   Ini, TOML  
   DATABASE\_URL\=postgres://db\_user:db\_password@localhost:5432/workout\_db  
   DEBUG\=True  
   SECRET\_KEY\=your-secret-key

4. **Run migrations**: uv run python manage.py migrate  
5. **Start Server**: uv run python manage.py runserver

---

**📊 Data Architecture**

The project uses a hierarchical relational model to ensure data integrity and query speed:

* **Workout**: Tracks the session date and user.  
* **LoggedExercise**: Acts as a bridge between a workout session and a specific exercise.  
* **Set**: Stores the specific reps and weight, linked to the LoggedExercise.

---

**📈 Tech Stack**

* **Language:** Python 3.12  
* **Framework:** Django 5.x  
* **Database:** PostgreSQL  
* **Data Science:** Pandas & Plotly  
* **Package Manager:** uv  
* **Containerization:** Docker & Docker Compose

 ---

**🤝 Contributing**

1. Fork the Project  
2. Create your Feature Branch (git checkout \-b feature/AmazingFeature)  
3. Commit your Changes (git commit \-m 'Add some AmazingFeature')  
4. Push to the Branch (git push origin feature/AmazingFeature)  
5. Open a Pull Request

 ---

**📄 License**

Distributed under the MIT License. See LICENSE for more information.

---