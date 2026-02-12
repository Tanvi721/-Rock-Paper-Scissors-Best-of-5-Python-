# 🎮 Rock Paper Scissors – Best of 5 (Python)

A colorful, terminal-based Rock Paper Scissors game built using Python.

This version includes:

✅ Real user input  
🏆 Best of 5 gameplay system  
📊 Live scoreboard after each round  
🧠 Smart AI opponent (40% counter logic)  
💾 Persistent high score saving using file handling  
🎨 Colored terminal output  

---

# Output:
<img width="1920" height="1009" alt="image" src="https://github.com/user-attachments/assets/c48685fa-e3da-4b55-a5c9-1c695e81b7e3" />
<img width="1920" height="1080" alt="Screenshot (62)" src="https://github.com/user-attachments/assets/7a9414d8-ae18-4046-9e61-774a66808efa" />



## 📸 Features

- Best of 5 rounds (first to 3 wins)
- AI opponent with semi-smart counter logic
- High score stored in `highscore.txt`
- Automatic high score loading on startup
- Updates high score only when beaten
- Clean and structured code
- ANSI colored output for better UI experience

---

## 🛠 Technologies Used

- Python 3.x
- random module
- file handling
- ANSI escape sequences (terminal colors)

No external libraries required.

---

## 📂 Project Structure

rock-paper-scissors/
│
├── game.py
├── highscore.txt (auto-created after first win)
└── README.md


---

## ▶️ How To Run

1. Make sure Python 3 is installed.
2. Save the script as: game.py
3. Run in terminal: python game.py
4. Play until someone reaches 3 wins.

---

## 💾 High Score System

- The game automatically creates:
   highscore.txt
- Stores highest number of wins achieved.
- Loaded automatically when game starts.
- Updates only if new score is higher.

Example file content: 3


---

## 🧠 AI Logic

The AI has:

- 60% random move chance
- 40% chance to counter your move

This makes the game:

- Slightly competitive
- Not fully predictable
- More engaging than pure random

---

## 🎨 Color System

ANSI escape codes are used to provide:

- 🟢 Green for wins
- 🔴 Red for losses
- 🔵 Blue for headings
- 🟡 Yellow for scoreboard

Works in most modern terminals.

---

## 🎯 Concepts Demonstrated

- While loops
- Conditional logic
- File handling
- Exception handling
- Class usage (for color management)
- Game loop structure
- Clean code organization

---

## 🚀 Future Improvements (Optional)

- Add player name & leaderboard
- Save multiple high scores using JSON
- Add difficulty levels
- Convert to GUI (Tkinter)
- Convert to Web App (HTML/CSS/JS)
- Add sound effects
- Add statistics tracking

---

## 📌 Requirements

- Python 3.7+
- Works on Windows, macOS, Linux

---

## 💡 Why This Project Is Portfolio-Ready

This project demonstrates:

✔ Core Python fundamentals  
✔ Clean program structure  
✔ File persistence  
✔ AI logic implementation  
✔ User interaction handling  

Great for beginner-to-intermediate Python portfolio projects.

---

## ⭐ If You Like It

Give it a star ⭐  
Fork it 🍴  
Improve it 🚀  
Share it 💻  

---

**Made with Python and logic 🧠**






