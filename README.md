#  CLI Quiz Game

An interactive terminal-based quiz application with categories, timer, scoring, and feedback.

## Features

- **4 built-in categories**: General Knowledge, Math, History, Science
- **Randomized question order** using `random.shuffle()`
- **Per-question timer** (15s / 30s / off)
- **Difficulty levels**: Easy, Medium, Hard per question
- **Score tracking** with percentage and progress bar
- **End-of-game review** of missed questions
- **Feedback messages**: Perfect / Excellent / Good / Try Again
- **External JSON question loader**
- **Error handling** via try/except throughout
- **Colorized terminal output** with ANSI codes
- **Play again loop**

## Usage

### Run with built-in questions
```bash
python quiz.py
```

### Run with custom JSON file
```bash
python quiz.py custom_questions.json
```

## JSON Question Format

```json
{
  "category_name": [
    {
      "question": "Your question here?",
      "choices": {
        "A": "Option A",
        "B": "Option B",
        "C": "Option C",
        "D": "Option D"
      },
      "answer": "A",
      "difficulty": "easy"
    }
  ]
}
```

- `difficulty` can be: `"easy"`, `"medium"`, or `"hard"`
- `answer` must be one of: `"A"`, `"B"`, `"C"`, `"D"`

## Scoring & Feedback

 Score %   Feedback              
 100%   _ Perfect Score!    
 80–99% _ Excellent!        
 60–79% _ Good job but eeeh!         
 40–59% _ You can do better! 
 0–39%  _  You should know more!        

## known bugs
None
 ## Support nad Contact information
 **email:** delarum7@gmail.com
 **Phone number:** 0792651083