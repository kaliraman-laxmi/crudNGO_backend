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
            username   VARCHAR(20)  NOT NULL UNIQUE,
            password   VARCHAR(255) NOT NULL,
            full_name  VARCHAR(30)  NOT NULL,
            email      VARCHAR(100) NOT NULL UNIQUE,
            role       VARCHAR(20)  NOT NULL,
            status     VARCHAR(10)  DEFAULT 'Active',
            created_at DATETIME     DEFAULT CURRENT_TIMESTAMP,
            updated_at DATETIME     DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
            is_active  TINYINT(1)   DEFAULT 1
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



    print("[INIT] Creating table 'members'...")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS members (
            id               INT AUTO_INCREMENT PRIMARY KEY,
            first_name       VARCHAR(30)  NOT NULL,
            last_name        VARCHAR(30)  NOT NULL,
            gender           VARCHAR(10)  NOT NULL,
            dob              DATE         NOT NULL,
            mobile           VARCHAR(10)  NOT NULL,
            email            VARCHAR(100) NOT NULL,
            address          VARCHAR(150) NOT NULL,
            city             VARCHAR(50)  NOT NULL,
            state            VARCHAR(50)  NOT NULL,
            country          VARCHAR(50)  DEFAULT 'India',
            aadhar           VARCHAR(14),
            membership_type  VARCHAR(20)  NOT NULL,
            start_date       DATE         NOT NULL,
            expiry_date      DATE         NOT NULL,
            photo            VARCHAR(255),
            status           VARCHAR(10)  DEFAULT 'Active',
            notes            VARCHAR(500),
            created_at       DATETIME     DEFAULT CURRENT_TIMESTAMP,
            updated_at       DATETIME     DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
            is_active        TINYINT(1)   DEFAULT 1
        )
    """)
    print("[INIT] Creating table 'volunteers'...")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS volunteers (
            id                  INT AUTO_INCREMENT PRIMARY KEY,
            first_name          VARCHAR(30)  NOT NULL,
            last_name           VARCHAR(30)  NOT NULL,
            gender              VARCHAR(10)  NOT NULL,
            dob                 DATE         NOT NULL,
            phone               VARCHAR(10)  NOT NULL,
            email               VARCHAR(100) NOT NULL,
            address             VARCHAR(150) NOT NULL,
            skills              VARCHAR(255) NOT NULL,
            availability_days   VARCHAR(20)  NOT NULL,
            timing              VARCHAR(20)  NOT NULL,
            id_proof            VARCHAR(255),
            status              VARCHAR(10)  DEFAULT 'Active',
            notes               VARCHAR(500),
            created_at          DATETIME     DEFAULT CURRENT_TIMESTAMP,
            updated_at          DATETIME     DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
            is_active           TINYINT(1)   DEFAULT 1
        )
    """)
    print("[INIT] Creating table 'events'...")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS events (
            id                    INT AUTO_INCREMENT PRIMARY KEY,
            event_name            VARCHAR(150) NOT NULL,
            event_type            VARCHAR(50)  NOT NULL,
            description           VARCHAR(300) NOT NULL,
            start_date            DATE         NOT NULL,
            end_date              DATE         NOT NULL,
            venue                 VARCHAR(150) NOT NULL,
            city                  VARCHAR(50)  NOT NULL,
            state                 VARCHAR(50)  NOT NULL,
            country               VARCHAR(50)  DEFAULT 'India',
            requirements          VARCHAR(300) NOT NULL,
            expected_participants INT,
            event_budget          INT,
            coordinator           VARCHAR(150) NOT NULL,
            volunteers_needed     INT,
            attachments           VARCHAR(500),
            created_at            DATETIME     DEFAULT CURRENT_TIMESTAMP,
            updated_at            DATETIME     DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
            is_active             TINYINT(1)   DEFAULT 1
        )
    """)
    print("[INIT] Creating table 'receipts'...")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS receipts (
            id              INT AUTO_INCREMENT PRIMARY KEY,
            receipt_number  VARCHAR(30)  NOT NULL UNIQUE,
            donation_id     INT          NOT NULL,
            donor_name      VARCHAR(100) NOT NULL,
            amount          DECIMAL(10,2) NOT NULL,
            issue_date      DATE         NOT NULL,
            generated_by    VARCHAR(50)  DEFAULT 'Admin',
            created_at      DATETIME     DEFAULT CURRENT_TIMESTAMP,
            updated_at      DATETIME     DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
            is_active       TINYINT(1)   DEFAULT 1,
            FOREIGN KEY (donation_id) REFERENCES donations(id)
                ON DELETE RESTRICT
                ON UPDATE CASCADE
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
