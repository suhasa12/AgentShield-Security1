# AgentShield - Database Setup

import sqlite3

DATABASE = "backend/agentshield.db"


def initialize_database():

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS activity_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            action TEXT,
            permission_status TEXT,
            risk_level TEXT,
            result TEXT,
            timestamp TEXT
        )
    """)

    connection.commit()
    connection.close()

    print("AgentShield database initialized successfully.")