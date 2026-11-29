# Python Development Internship – Project Documentation

## 1. Overview

This folder contains the documentation for six Python programming tasks completed as part of my **Python Development Internship at Saiket System**.

These projects provided practical experience in Python programming, data structures, file handling, API integration, exception handling, and web scraping.

## 2. Technologies Used

- **Python:** Main programming language.
- **Random Module:** Generating random numbers.
- **Dictionaries:** Storing and managing task details and word frequencies.
- **File Handling:** Reading and modifying text files.
- **Requests:** Sending HTTP requests and retrieving API or website data.
- **BeautifulSoup:** Extracting information from HTML content.
- **Exception Handling:** Managing errors during program execution.

## 3. Tasks Completed

### Task 1: Guess the Number Game

**Source File:** `guess_number.py`

**Description:**

Developed a number guessing game in Python where the program generates a random number between 1 and 100. The user tries to guess the selected number, and the program provides hints until the correct number is guessed.

**Features:**
- Generates a random number between 1 and 100.
- Accepts guesses from the user.
- Displays a hint when the guess is too low.
- Displays a hint when the guess is too high.
- Counts the number of attempts.
- Displays a congratulatory message when the correct number is guessed.

**Concepts Used:**
- Random module.
- While loop.
- Conditional statements.
- User input.
- Variables and counters.

**Output Screenshot:**

<img width="973" height="706" alt="image" src="https://github.com/user-attachments/assets/f7582ff4-1ff3-4392-b84e-acfb09ba3698" />

---

### Task 2: To-Do List Application

**Source File:** `to_do_list.py`

**Description:**

Developed a menu-driven To-Do List application using Python dictionaries. The application allows users to add tasks, view existing tasks, and mark tasks as completed.

**Features:**
- Add new tasks with unique task numbers.
- View all available tasks.
- Display task descriptions and their status.
- Mark tasks as completed.
- Display pending and completed task statuses.
- Exit the application through the menu.

**Concepts Used:**
- Dictionaries.
- Loops.
- Conditional statements.
- User input.
- Menu-driven programming.

**Output Screenshot:**

<img width="1022" height="690" alt="image" src="https://github.com/user-attachments/assets/6877b847-969e-4e5e-9177-0caaebc50c79" />

<img width="1001" height="535" alt="image" src="https://github.com/user-attachments/assets/efa04a52-d68c-4213-bbdd-b11a9b8b1ece" />

---

### Task 3: Text File Analysis and Word Count

**Source File:** `word_count.py`

**Description:**

Developed a Python program that reads a text file and generates an analysis report containing the total number of lines, words, and characters. It also calculates word frequency and displays the top 10 most frequent words.

**Features:**
- Accepts a text file name from the user.
- Reads the contents of the file.
- Counts the total number of lines.
- Counts the total number of words.
- Counts the total number of characters.
- Calculates word frequency.
- Displays the top 10 frequently occurring words.
- Handles file-not-found errors.

**Concepts Used:**
- File handling.
- Lists.
- Dictionaries.
- String manipulation.
- Sorting.
- Loops.
- Exception handling.

**Output Screenshot:**

<img width="974" height="685" alt="image" src="https://github.com/user-attachments/assets/2e8a8de1-6b34-4dbc-818a-8ebfc223d0d4" />

---

### Task 4: File Handling and Word Replacement

**Source File:** `file_handling.py`

**Description:**

Developed a Python program that reads a text file, searches for a specified word, and replaces its occurrences with another word. The modified content is then written back into the same file.

**Features:**
- Accepts a text file name from the user.
- Reads the existing file content.
- Accepts the word to search for.
- Accepts the replacement word.
- Replaces matching occurrences in the content.
- Writes the modified content back into the original file.
- Handles file-not-found and permission errors.

**Concepts Used:**
- File handling.
- Read and write operations.
- String replace method.
- User input.
- Exception handling.

**Output Screenshot:**

<img width="970" height="295" alt="image" src="https://github.com/user-attachments/assets/67e23854-0fe7-4ce9-9f56-1c086c1d6f87" />

---

### Task 5: Currency Converter

**Source File:** `currency.py`

**Description:**

Developed a Python-based currency converter that retrieves the latest available exchange-rate data from an external API. The application accepts an amount, source currency, and target currency, then calculates and displays the converted amount.

**Features:**
- Retrieves exchange rates using an external API.
- Accepts the amount to be converted.
- Accepts the source currency code.
- Accepts the target currency code.
- Validates currency codes against the retrieved exchange rates.
- Calculates and displays the converted amount.
- Handles invalid numeric input and network errors.

**Concepts Used:**
- Requests library.
- API integration.
- JSON response handling.
- Dictionaries.
- Conditional statements.
- Exception handling.
- Arithmetic operations.

**API Used:**

`https://open.er-api.com/v6/latest/USD`

**Output Screenshot:**

<img width="961" height="366" alt="image" src="https://github.com/user-attachments/assets/addb3366-36a3-495c-add7-7f597bb27614" />

---

### Task 6: Web Scraping – News Headlines

**Source File:** `web.py`

**Description:**

Developed a Python web scraping program using Requests and BeautifulSoup to retrieve news headlines from the Telangana Today website. The program extracts headline information from HTML heading tags and displays up to 10 headlines.

**Features:**
- Connects to the Telangana Today website.
- Sends an HTTP request to retrieve webpage content.
- Checks the HTTP response status.
- Parses HTML content using BeautifulSoup.
- Extracts headline information from `h2` tags.
- Displays up to 10 non-empty headlines.
- Handles network and other unexpected errors.

**Concepts Used:**
- Web scraping.
- Requests library.
- BeautifulSoup.
- HTML parsing.
- HTTP requests.
- Exception handling.
- Loops and string methods.

**Website Used:**

[Telangana Today](https://telanganatoday.com/)

**Output Screenshot:**

<img width="974" height="512" alt="image" src="https://github.com/user-attachments/assets/e1939803-ade7-47f5-b37e-bee478386b07" />

---

## 4. Project Folder Structure

```text
Python-Development-Internship/
│
├── Tasks/
│   ├── guess_number.py
│   ├── to_do_list.py
│   ├── word_count.py
│   ├── file_handling.py
│   ├── currency.py
│   ├── web.py
│   ├──README.md
│
└── README.md
```

## 5. Prerequisites

- Python installed on your system.
- A Python-compatible IDE or terminal.
- Internet connection for the Currency Converter and Web Scraping tasks.
- Required Python libraries:
  - `requests`
  - `beautifulsoup4`

### Install Required Libraries

```bash
pip install requests beautifulsoup4
```

## 6. How to Run the Programs

Navigate to the respective task folder and execute the following commands.

**Task 1 – Guess the Number Game**
```bash
python guess_number.py
```

**Task 2 – To-Do List Application**
```bash
python to_do_list.py
```

**Task 3 – Word Count**
```bash
python word_count.py
```

**Task 4 – File Handling**
```bash
python file_handling.py
```

**Task 5 – Currency Converter**
```bash
python currency.py
```

**Task 6 – Web Scraping**
```bash
python web.py
```

For the Word Count and File Handling programs, provide the name of an existing text file when prompted.

## 7. Learning Outcomes

Through these tasks, I gained practical experience in:

- Understanding Python fundamentals.
- Using loops and conditional statements.
- Working with lists and dictionaries.
- Generating random numbers.
- Developing menu-driven applications.
- Reading and modifying text files.
- Performing word and character analysis.
- Integrating external APIs using Requests.
- Extracting webpage content using BeautifulSoup.
- Handling exceptions and runtime errors.

## 8. Conclusion

Completing these six Python programming tasks helped me strengthen my programming fundamentals and develop practical problem-solving skills. The projects provided hands-on experience in file operations, data processing, API integration, and web scraping.

**Internship Organization:** Saiket System

**Internship Domain:** Python Development
