CREATE TABLE IF NOT EXISTS matches (
    match_number INTEGER PRIMARY KEY,
    round_number TEXT,
    match_year INTEGER,
    match_month INTEGER,
    match_day INTEGER,
    match_time TIME,
    location VARCHAR(255),
    home_team VARCHAR(100),
    away_team VARCHAR(100),
    group_name VARCHAR(50),
    result VARCHAR(50)
);