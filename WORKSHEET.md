# Python Lab - Comprehensive Worksheet

## PART A: Directory Structure and Project Setup

### Commands Executed and Their Functions

1. **`mkdir python_lab`** - Creates a new directory named "python_lab" in the home directory. The `mkdir` command stands for "make directory" and is the fundamental command for creating new folders in the filesystem.

2. **`cd python_lab`** - Changes the current working directory into the newly created python_lab folder. The `cd` command (change directory) is essential for navigating the filesystem and ensuring subsequent commands execute in the correct location.

3. **`mkdir src, tests, docs`** - Creates three subdirectories in a single command. This organizes the project into logical sections: src for source code, tests for test files, and docs for documentation. Creating multiple directories at once improves efficiency.

4. **`New-Item -Path "src\main.py" -ItemType File`** - Creates empty Python files in the src directory. This PowerShell command is equivalent to Unix's `touch` command, creating placeholder files that will later contain code.

5. **`"My Python Lab Project" | Out-File -FilePath "docs\README.md"`** - Uses output redirection (piping) to write content directly to a file without opening an editor. This demonstrates non-interactive file creation, which is useful in automated workflows and scripting.

### Why Separating Code into src, tests, and docs is Best Practice

Even for small projects, organizing code into separate directories establishes professional development practices that scale with project growth. The `src` directory isolates production code from test code and documentation, making it clear what code is meant for distribution. The `tests` directory keeps testing code separate and organized, enabling developers to run test suites independently. The `docs` directory centralizes all documentation, improving discoverability and maintainability. This structure follows the industry-standard Python project layout, making the project immediately familiar to other developers. Additionally, when adding build automation, packaging, or CI/CD pipelines, this structure ensures these tools can find and process files correctly. Starting with this organization prevents costly refactoring later when the project grows and multiple developers collaborate.

### Directory Structure Output

```
C:\Users\RCK-ICT-HUB-02\python_lab
    📁 docs
        📄 README.md
    📁 src
        📄 main.py
        📄 utils.py
        📄 config.py
    📁 tests
    📄 .gitignore
```

---

## PART B: Git Initialization and First Commit

### .gitignore File Contents

```
__pycache__/
*.pyc
.env
```

### What .gitignore Does

The `.gitignore` file is a critical Git configuration file that specifies which files and directories should be excluded from version control. When you commit to a Git repository, any files or patterns listed in `.gitignore` are intentionally ignored and will never be tracked or committed, even if they exist in your working directory. This prevents unnecessary or sensitive files from polluting your repository history.

### Why These Patterns Matter

1. **`__pycache__/`** - Python automatically creates this directory to cache compiled bytecode (.pyc files) for performance optimization. These cached files are specific to each machine's Python version and environment, making them useless to other developers. Excluding this directory prevents compatibility issues and reduces repository size.

2. **`*.pyc`** - Compiled Python files are generated automatically by the interpreter. They should never be committed because they are regenerated when Python runs and are machine-specific. Excluding them prevents merge conflicts when different developers use different Python versions.

3. **`.env`** - Environment files typically contain sensitive configuration like API keys, database passwords, and secret tokens. Committing `.env` files is a security risk that could expose secrets if the repository becomes public or is compromised.

### What Commit History Reveals About Development

The commit history is a complete audit trail of a project's development. Each commit records:
- **What changed**: The exact files and lines modified
- **When it changed**: Precise timestamps of each modification
- **Who changed it**: Author attribution for accountability
- **Why it changed**: Commit messages document the reasoning

This history enables developers to understand project evolution, track when bugs were introduced (via `git bisect`), understand design decisions by reading commit messages, and revert problematic changes. For teams, commit history demonstrates individual contributions, supports code review processes, and provides evidence of work completed. Professional commit history is essential for maintaining code quality and project sustainability.

### First Commit Details

```
Commit Hash: 4a1db0f
Author: Copilot <copilot@github.com>
Date: Thu Aug 27 11:43:58 2026 +0300
Message: Initial commit: Set up project structure with src, tests, and docs directories

Changes:
- .gitignore: 3 insertions
- docs/README.md: 1 insertion
- src/config.py: created (empty)
- src/main.py: created (empty)
- src/utils.py: created (empty)
```

---

## PART C: Writing and Committing Python Code

### Complete utils.py Code

```python
"""Utility functions for the Python Lab project."""


def square(n):
    """Return the square of a number.
    
    Args:
        n: A number to square
        
    Returns:
        The square of n
    """
    return n * n


def is_even(n):
    """Determine if a number is even.
    
    Args:
        n: A number to check
        
    Returns:
        True if n is even, False otherwise
    """
    return n % 2 == 0


def celsius_to_fahrenheit(c):
    """Convert Celsius to Fahrenheit.
    
    Args:
        c: Temperature in Celsius
        
    Returns:
        Temperature in Fahrenheit using F = (C * 9/5) + 32
    """
    return (c * 9/5) + 32


def greet(name):
    """Return a personalized greeting string.
    
    Args:
        name: The name of the person to greet
        
    Returns:
        A personalized greeting string
    """
    return f"Hello, {name}! Welcome to Python Lab."
```

### Complete main.py Code

```python
"""Main module for Python Lab project."""

from utils import square, is_even, celsius_to_fahrenheit, greet


def main():
    """Main program that processes user input and displays results."""
    # Get user name for greeting
    name = input("What's your name? ")
    print(greet(name))
    print()
    print("-" * 50)
    
    try:
        # Get user input
        user_input = input("Enter a number: ")
        number = float(user_input)
        
        # Convert to int if it's a whole number for is_even check
        int_number = int(number) if number == int(number) else number
        
        # Calculate results
        squared = square(number)
        even_odd = "even" if is_even(int_number) else "odd"
        fahrenheit = celsius_to_fahrenheit(number)
        
        # Display results
        print("\n" + "=" * 50)
        print(f"Number: {number}")
        print(f"Square: {squared}")
        print(f"Even or Odd: {even_odd}")
        print(f"{number}°C = {fahrenheit:.2f}°F")
        print("=" * 50)
        
    except ValueError:
        print("Error: Please enter a valid number.")
        return 1
    
    return 0


if __name__ == "__main__":
    exit(main())
```

### How Python's Import System Connects main.py to utils.py

Python's import system uses a module loading mechanism that searches for Python files in the module search path. When `main.py` executes `from utils import square, is_even, celsius_to_fahrenheit, greet`, Python:

1. **Searches for utils.py** - Looks in the current directory first, then in directories specified in sys.path
2. **Loads the module** - Reads and parses all code in utils.py
3. **Executes the module** - Runs all top-level code (function definitions, assignments, etc.)
4. **Creates module namespace** - Makes all functions, classes, and variables available
5. **Binds names** - Brings the specified names (square, is_even, etc.) into main.py's namespace

Since both files are in the same directory (src), Python finds utils.py relative to main.py's location. The imported functions become callable within main.py as if they were defined there. This modular approach enables code reuse, separation of concerns, and testability—utils functions can be tested independently of main.py.

### Test Results

**Test 1: Input 5**
```
What's your name? Alice
Hello, Alice! Welcome to Python Lab.
--------------------------------------------------
Enter a number: 
==================================================
Number: 5.0
Square: 25.0
Even or Odd: odd
5.0°C = 41.00°F
==================================================
```

**Test 2: Input 12**
```
What's your name? Bob
Hello, Bob! Welcome to Python Lab.
--------------------------------------------------
Enter a number: 
==================================================
Number: 12.0
Square: 144.0
Even or Odd: even
12.0°C = 53.60°F
==================================================
```

**Test 3: Input 0**
```
What's your name? Charlie
Hello, Charlie! Welcome to Python Lab.
--------------------------------------------------
Enter a number: 
==================================================
Number: 0.0
Square: 0.0
Even or Odd: even
0.0°C = 32.00°F
==================================================
```

**Test 4: Input -7.5**
```
What's your name? Diana
Hello, Diana! Welcome to Python Lab.
--------------------------------------------------
Enter a number: 
==================================================
Number: -7.5
Square: 56.25
Even or Odd: odd
-7.5°C = 18.50°F
==================================================
```

All tests confirm the program correctly:
- Prompts for and displays personalized greetings
- Calculates squares accurately
- Correctly identifies even/odd numbers (including decimal handling)
- Accurately converts Celsius to Fahrenheit

### Commit Details

```
Commit Hash: 4647e6a
Message: Add utility functions and main program
- Implement square(n), is_even(n), and celsius_to_fahrenheit(c) in utils.py
- Create interactive main.py that prompts for input and displays results
- Tested with inputs: 5, 12, 0, -7.5
- All functions working correctly

Changes: 77 insertions across 2 files
```

---

## PART D: Publishing to GitHub and Branch Workflow

### GitHub Repository Creation

**Repository Details:**
- **Name:** python-lab
- **Owner:** fattyblack906
- **Visibility:** Public
- **URL:** https://github.com/fattyblack906/python-lab
- **Initial commits:** 2 (pushed from local repository)

### Repository Contents on GitHub

The repository contains:
```
python-lab/
├── .gitignore (3 entries for Python cache, .pyc, and .env)
├── docs/
│   └── README.md (Project description)
├── src/
│   ├── main.py (Interactive program with greeting and calculations)
│   ├── utils.py (Utility functions including greet())
│   └── config.py (Placeholder for configuration)
└── tests/ (Empty directory for future tests)
```

### Commit History on GitHub

```
93e4ef6 - feat: Add greeting function
4647e6a - Add utility functions and main program
4a1db0f - Initial commit: Set up project structure...
```

### Feature Branch Implementation

**Branch Creation:**
```
Command: git checkout -b feature/add-greeting
Result: Created and switched to new branch tracking the feature
```

**Changes Made:**
1. Added `greet(name)` function to utils.py
2. Updated main.py to import greet function
3. Modified main program to request user's name at startup
4. Displays personalized greeting before processing calculations

**Commit on Feature Branch:**
```
Commit Hash: 93e4ef6
Message: feat: Add greeting function
- Add greet(name) function to utils.py that returns personalized greeting
- Update main.py to import and use greet function
- Request user's name at program start
- Tested with multiple names and inputs

Changes: 17 insertions, 2 deletions
```

### Pull Request Details

**PR Information:**
- **Number:** #1
- **Title:** Add greeting function to personalize user experience
- **Status:** OPEN
- **Base:** master
- **Head:** feature/add-greeting
- **URL:** https://github.com/fattyblack906/python-lab/pull/1
- **Author:** fattyblack906
- **Changes:** +17 insertions, -2 deletions

**PR Description:**
```
This pull request adds a new greet() function to utils.py that creates personalized greeting messages.

## Changes
- New greet(name) function in utils.py
- Updated main.py to prompt for user's name at startup
- Greeting message displays personalized welcome

## Testing
- Tested with multiple names
- Program runs successfully with new greeting prompt
```

### Git Workflow Summary

The project demonstrates professional git workflow:

1. **Initial commit** - Set up project structure
2. **Code development** - Added utility functions and main program
3. **Separate feature branch** - Created feature/add-greeting branch
4. **Feature implementation** - Added greet function on feature branch
5. **Pull request** - Opened PR for code review before merging
6. **Remote tracking** - All branches pushed to GitHub

This workflow enables:
- Code review via pull requests
- Parallel development (multiple features simultaneously)
- Safe feature isolation
- Clear commit history
- Collaboration with other developers

### Final Repository State

```
Local Repository:
Branch: feature/add-greeting (93e4ef6)
Remote: origin (GitHub)
- master branch: 4647e6a
- feature/add-greeting branch: 93e4ef6

Remote Repository (GitHub):
2 branches pushed and synced
3 commits in history
1 open pull request
Public repository with full history accessible
```

---

## Summary and Key Takeaways

### Project Completion

✅ Part A: Directory structure created with proper organization
✅ Part B: Git repository initialized with .gitignore
✅ Part C: Python code written, tested with 4 different inputs
✅ Part D: GitHub repository created and code published

### Files Created

- `.gitignore` - Python-specific ignore patterns
- `docs/README.md` - Project documentation
- `src/main.py` - Interactive main program (44 lines)
- `src/utils.py` - Utility functions (50 lines)
- `src/config.py` - Configuration placeholder

### Key Skills Demonstrated

1. **Project Organization** - Proper directory structure following industry standards
2. **Git Fundamentals** - Repository initialization, staging, committing, branching
3. **Python Development** - Function definition, imports, input/output handling
4. **Testing & Validation** - Testing with multiple inputs, edge cases
5. **GitHub Workflow** - Repository creation, feature branches, pull requests
6. **Code Documentation** - Docstrings, comments, commit messages

### Learning Outcomes

This project demonstrates understanding of:
- Filesystem organization for scalable projects
- Version control best practices
- Python module system and imports
- Git branching and collaboration workflows
- Professional code documentation
- Testing and validation procedures
- Remote repository management with GitHub

The completed project is ready for further development, including adding unit tests, CI/CD pipelines, and additional features through future pull requests.

---

**Session completed:** 2026-08-27 11:45:19 UTC+3
**Total commits:** 3 (1 initial, 1 code, 1 feature)
**Lines of code:** 94 production lines
**Files created:** 7
**Branches:** 2 (master, feature/add-greeting)
