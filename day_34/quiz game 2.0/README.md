# Quizy (v2.0)

**Quizy** is a desktop True/False trivia application built with Python and Tkinter. It demonstrates object-oriented programming (OOP), REST API integration, and event-driven GUI development by fetching live trivia questions from the [Open Trivia Database (OpenTDB) API](https://opentdb.com/) and presenting them in an interactive desktop interface.

---

## Key Features

- **Live API Integration**: Dynamically fetches 10 True/False trivia questions on startup using the `requests` library.
- **Modular OOP Architecture**: Separates data fetching, data modeling, quiz state management, and UI rendering into dedicated Python modules.
- **Event-Driven Desktop GUI**: Built with Tkinter, featuring a custom dark-teal theme (`#375362`), a central question canvas, live score tracking, and icon-based True/False controls.
- **Real-Time Visual Feedback**: Highlights the question canvas green for correct answers and red for incorrect answers, automatically advancing to the next question after a 1-second delay (`window.after`).
- **Clean Text Rendering**: Decodes HTML entities returned by the API using Python's built-in `html.unescape()` so special characters display properly.

---

## Tech Stack & Concepts Demonstrated

- **Language**: Python 3
- **GUI Framework**: `tkinter`
- **HTTP Client**: `requests`
- **Standard Library**: `html`
- **Core Concepts**: Object-Oriented Programming (OOP), REST API consumption, JSON parsing, separation of concerns, and asynchronous GUI callbacks.

---

## Project Architecture

```text
.
├── data.py              # Handles API request configuration and fetches raw trivia data
├── main.py              # Application entry point; builds Question objects and initializes the app
├── question_model.py    # Defines the Question data model
├── quiz_brain.py        # Encapsulates quiz state, progression, and answer validation
├── ui.py                # Manages the Tkinter GUI, layout, and user interactions
└── images/
    ├── true.png         # Icon asset for the True button
    └── false.png        # Icon asset for the False button
```

### Module Breakdown

- **`data.py`**  
  Configures `QUIZ_PARAMETERS` (`amount: 10`, `type: "boolean"`), sends a GET request to `https://opentdb.com/api.php`, validates the response status, and exposes the parsed results as `question_data`.
- **`question_model.py`**  
  Defines the `Question(q_text, q_answer)` class to represent each trivia item with `text` and `answer` attributes.
- **`quiz_brain.py`**  
  Defines the `QuizBrain(q_list)` class, which tracks `question_number`, `question_list`, and `score`, and provides:
  - `still_has_questions()` – Checks whether unanswered questions remain.
  - `next_question()` – Retrieves the current `Question` and advances the index.
  - `check_answer(u_answer, correct_answer)` – Evaluates the user's response and updates the score.
- **`ui.py`**  
  Defines `QuizUserInterface(quizbrain)`, which constructs the Tkinter window, score label, question canvas, and True/False buttons. Handles user input via `true_button_pressed()`, `false_button_pressed()`, `show_next_question()`, and `show_result()`.
- **`main.py`**  
  Uses `creating_data(data)` to transform raw API dictionaries into a `question_bank` of `Question` objects, then wires together `QuizBrain` and `QuizUserInterface`.

---

## Getting Started

### Prerequisites

- Python 3.x
- `requests` library
- `tkinter` (bundled with standard Python installations)
- Image assets located at `images/true.png` and `images/false.png`

### Installation & Running Locally

1. Clone the repository:
   ```bash
   git clone <your-repository-url>
   cd <your-repository-folder>
   ```

2. Install the required dependency:
   ```bash
   pip install requests
   ```

3. Launch the application:
   ```bash
   python main.py
   ```

---

## Roadmap & Planned Improvements (v3.0)

Version 2.0 focuses on delivering a working, modular desktop application. The upcoming **v3.0** release will focus on code quality, maintainability, and refactoring:

- **Cleaner Naming Conventions**: Standardizing function, parameter, and variable names across all modules for better readability.
- **Reduced Code Duplication**: Consolidating shared logic between the True and False button handlers.
- **Improved Separation of Concerns**: Moving API calls into dedicated functions and handling HTML unescaping during data construction rather than inside the UI layer.
- **Type Annotations & Edge-Case Fixes**: Adding Python type hints and refining end-of-quiz feedback timing.