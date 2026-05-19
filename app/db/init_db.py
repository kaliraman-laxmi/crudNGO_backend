# db/init_db.py
# Run this file ONCE to create the database and tables
# Command: python -m app.db.init_db

import mysql.connector
from app.db.database import DB_CONFIG

def init():
    # Connect without selecting a database first
    cfg = {k: v for k, v in DB_CONFIG.items() if k != "database"}
    conn = mysql.connector.connect(**cfg)
    cursor = conn.cursor()

    db_name = DB_CONFIG["database"]
    print(f"[INIT] Creating database '{db_name}'...")
    cursor.execute(f"CREATE DATABASE IF NOT EXISTS {db_name}")
    cursor.execute(f"USE {db_name}")

    print("[INIT] Creating table 'users'...")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id         INT AUTO_INCREMENT PRIMARY KEY,
            username   VARCHAR(100) NOT NULL UNIQUE,
            email      VARCHAR(150) NOT NULL UNIQUE,
            password   VARCHAR(255) NOT NULL,
            is_active  BOOLEAN DEFAULT TRUE,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    print("[INIT] Creating table 'employees'...")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS employees (
            id         INT AUTO_INCREMENT PRIMARY KEY,
            first_name VARCHAR(100) NOT NULL,
            last_name  VARCHAR(100) NOT NULL,
            email      VARCHAR(150) NOT NULL UNIQUE,
            phone      VARCHAR(20),
            department VARCHAR(100),
            position   VARCHAR(100),
            salary     DECIMAL(10,2),
            is_active  BOOLEAN DEFAULT TRUE,
            created_at DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    """)

    print("[INIT] Creating table 'donations'...")
    cursor.execute("""
         CREATE TABLE IF NOT EXISTS donations (       
             id                 INT AUTO_INCREMENT PRIMARY KEY,
             donor_type         VARCHAR(100) NOT NULL,
             donor_name         VARCHAR(100) NOT NULL,
             donation_date      DATETIME DEFAULT CURRENT_TIMESTAMP,
             donation_category  VARCHAR(100) NOT NULL,
             amount             DECIMAL(10,2) NOT NULL,
             payment_method     ENUM('Cash', 'Bank Transfer', 'Card'),
             transaction_id     VARCHAR(100),
             receipt_required   ENUM('Yes', 'No'),  
             receipt_number     VARCHAR(100),
             email_donor        VARCHAR(150),
             notes              VARCHAR(300),
             created_at         DATETIME DEFAULT CURRENT_TIMESTAMP,
             updated_at         DATETIME DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
             is_active          BOOLEAN DEFAULT TRUE
         )
     """)

    print("[INIT] Creating table 'participants'...")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS participants (
            participant_id        INT AUTO_INCREMENT PRIMARY KEY,
            participant_name      VARCHAR(50) NOT NULL,
            participant_phone     VARCHAR(50),
            participant_email     VARCHAR(150),
            participant_aadhaar   VARCHAR(50),
            participant_address   VARCHAR(150),
            participant_type      ENUM('member' , 'volunteer', 'external'),
            registration_date     TIMESTAMP DEFAULT CURRENT_TIMESTAMP ,
            is_active             BOOLEAN DEFAULT TRUE
        )
     """)

    print("[INIT] Creating table 'events'...")
    cursor.execute("""
         CREATE TABLE IF NOT EXISTS events (   
            event_id                INT AUTO_INCREMENT PRIMARY KEY,
            participant_id          INT,
            event_name              VARCHAR(150),
            event_type              ENUM('Book fair' , 'Health camp', 'Tournament'),
            description             VARCHAR(300),
            start_date              DATE,
            end_date                DATE,
            venue                   VARCHAR(150),
            city                    VARCHAR(50),
            requirements            VARCHAR(150),
            expected_participants   INT,
            event_budget            INT,
            coordinator             VARCHAR(150),
            volunteers_needed       INT,
            attachments             VARCHAR(500),
            created_at              TIMESTAMP DEFAULT CURRENT_TIMESTAMP
         )
     """)
# THESE CODES WILL BE SET INSIDE IN THE EVENTS TABLE WHEN PARTICIPANT TABLE WILL BE CREATED.:
    # FOREIGN KEY (participant_id) REFERENCES participant (participant_id)
    # ON DELETE CASCADE
    # ON UPDATE CASCADE

    conn.commit()
    cursor.close()
    conn.close()
    print("[INIT] Done ✅")

if __name__ == "__main__":
    init()
