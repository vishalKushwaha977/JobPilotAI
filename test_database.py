from database.database import DatabaseManager

db = DatabaseManager()

print("Database connection successful!")
db.create_tables() 
# db.add_job(
#     "Amazon",
#     "Java Developer",
#     "Remote",
#     "$120000",
#     "https://amazon.jobs/123",
#     "Java Spring Boot Developer"
# )
jobs = db.get_jobs()

for job in jobs:
    print(job)

db.connection.close()