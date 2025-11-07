🌸 Stream Period Tracker
A modern, desktop-based menstrual health tracker built with Python and CustomTkinter. Stream empowers users to log daily symptoms, moods, and cravings, visualize trends, and predict future cycles—all in a clean, dark-themed interface backed by a MySQL database.

🧩 Features
- 📅 Date selection via calendar
- 🩸 Bleeding type logging (Heavy, Light, Spotting)
- 🤕 Pain tracking (Cramps, Headache, Migraine, Ovulation pain, Backache)
- 😌 Mood tracking (Happy, Sad, Stressed, Fine, Angry, Tired)
- 🍟 Craving logging (Salty, Sweet, Spicy)
- 🌡️ Temperature sensation (Hot, Cold, Normal)
- 📝 Notes input (free text)
- 📊 Chart view of recorded data
- 📈 Cycle stats and next period prediction
- 🗃️ MySQL database integration
- 🌙 Dark mode UI with CustomTkinter


component             Description
python            core programming language
CustomTKinter     Modern Ui framework for Tkinter
tkcalendar          Calendar widget for date selection
MySql connector     Database Communication and queries
Matplotlib           Data visualisation for charting


🚀 Setup Instructions
1. Clone the Repository
git clone https://github.com/Ruecode3108/stream-period-tracker.git
cd stream-period-tracker


2. Install Dependencies
pip install customtkinter tkcalendar matplotlib mysql-connector-python


3. Configure Database
Create a file named db_config.py in the root directory:
DB_HOST = "localhost"
DB_USER = "your_username"
DB_PASSWORD = "your_password"
DB_NAME = "period"


4. Import the SQL Dump
If you have a file like period_dump.sql, import it into your MySQL server:
mysql -u your_username -p period < period_dump.sql


This will create the period table with all necessary columns:
Period_date DATE PRIMARY KEY,
Bleeding_type VARCHAR(20),
Pain VARCHAR(20),
Mood VARCHAR(20),
Craving VARCHAR(20),
Temperature VARCHAR(20),
Notes TEXT


5. Run the App
python main.py



📂 File Structure
stream-period-tracker/
├── main.py             # Main application logic
├── db_config.py        # Database credentials (user-created)
├── period_dump.sql     # SQL file to initialize the database
├── README.md           # Project documentation



🎓 Academic Context
This project was developed as part of an independent study focused on building a health-focused desktop application using Python and GUI frameworks. It demonstrates:
- Event-driven UI design with CustomTkinter
- Integration of calendar and form-based inputs
- Use of MySQL for persistent data storage
- Basic data visualization and cycle prediction logic
- Modular, maintainable code structure

If you’d like, I can help you write a short academic abstract or GitHub project description to go with this. Just say the word.
