# Task 1

## Project Overview

This is a Django-based project for **Task 1** at Multiicon.

## Features

- User management
- Task/activities tracking  
- Workspace management
- Configuration settings

## Tech Stack

- **Backend**: Django
- **Python** version: (check `requirements.txt`)
- Virtual Environment included

## Setup Instructions

1. Clone the repository:
   ```bash
   git clone https://github.com/faster-1234/task1.git
   cd task1
   ```

2. Activate virtual environment:
   ```bash
   # Windows
   venv\Scripts\activate
   # Mac/Linux
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run migrations:
   ```bash
   python manage.py migrate
   ```

5. Start the server:
   ```bash
   python manage.py runserver
   ```

## Project Structure

```
├── activities/
├── config/
├── tasks/
├── users/
├── workspaces/
├── manage.py
└── README.md
```

## Contributing

Feel free to submit issues and pull requests.

## License

This project is private for Multiicon.