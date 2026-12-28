CREATE TABLE IF NOT EXISTS players(
  player_id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(30) UNIQUE NOT NULL,
  password VARCHAR(100) NOT NULL,
  score INT DEFAULT 0,
  xp INT DEFAULT 0,
  level INT DEFAULT 1);
CREATE TABLE IF NOT EXISTS questions(
  question_id INT AUTO_INCREMENT PRIMARY KEY,
  level INT NOT NULL,
  category VARCHAR(30),
  question TEXT NOT NULL,
  option_a VARCHAR(150), option_b VARCHAR(150),
  option_c VARCHAR(150), option_d VARCHAR(150),
  answer CHAR(1) NOT NULL,
  points INT DEFAULT 100,
  hint VARCHAR(200));
