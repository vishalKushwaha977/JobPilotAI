import sqlite3

class DatabaseManager:

    def __init__(self, db_name="database/jobpilot.db"):
        self.connection = sqlite3.connect(db_name)
        self.cursor = self.connection.cursor()

    def create_tables(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS jobs(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            company TEXT,

            title TEXT,

            location TEXT,

            salary TEXT,

            url TEXT UNIQUE,

            description TEXT,

            match_score INTEGER,

            applied INTEGER DEFAULT 0
        )
        """)

        self.connection.commit()
    def add_job(self, company, title, location, salary, url, description):
        self.cursor.execute("""
            INSERT OR IGNORE INTO jobs
            (company, title, location, salary, url, description)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            company,
            title,
            location,
            salary,
            url,
            description
        ))

        self.connection.commit()
        
    def get_jobs(self):
        self.cursor.execute("SELECT * FROM jobs")
        return self.cursor.fetchall()
    
    def close(self):
        self.connection.close()