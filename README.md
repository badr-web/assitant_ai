## Installation and Setup (Windows CMD)

After cloning the repository, follow these steps:

### 1. Navigate to the project directory

```cmd
cd project-name
```

### 2. Create a virtual environment

```cmd
python -m venv .venv
```

### 3. Activate the virtual environment

```cmd
.venv\Scripts\activate
```

### 4. Install the required dependencies

```cmd
pip install -r requirements.txt
```

### 5. Create the .env file

```cmd
notepad .env
```

Add your OpenRouter API key and save the file:

```env
OPENROUTER_API_KEY=your_api_key_here
```

### 6. Run the application

```cmd
python main.py
```

### 7. Deactivate the virtual environment (optional)

```cmd
deactivate
```

## Security Note

Never share your API key or upload your `.env` file to GitHub.
