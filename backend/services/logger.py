# AgentShield - Activity Logger

import sqlite3
from datetime import datetime

DATABASE = "backend/agentshield.db"


def log_activity(action, permission_status, risk_level, result):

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

    cursor.execute("""
        INSERT INTO activity_logs
        (action, permission_status, risk_level, result, timestamp)
        VALUES (?, ?, ?, ?, ?)
    """, (
        action,
        permission_status,
        risk_level,
        result,
        datetime.now().isoformat()
    ))

    connection.commit()
    connection.close()


def get_logs():

    connection = sqlite3.connect(DATABASE)
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM activity_logs ORDER BY id DESC")

    logs = cursor.fetchall()

    connection.close()

    return logs