# Day 4: Todo List CLI - Detailed Tutorial

## 🎯 Konsep Baru Yang Dipelajari

- ✅ File I/O (read/write files)
- ✅ JSON format dan `json` module
- ✅ List comprehensions
- ✅ Dictionary data structure
- ✅ Datetime module
- ✅ os module (file existence check)
- ✅ Data persistence

---

## 📚 Konsep Kunci Dijelaskan

### 1. **File I/O - Reading & Writing**
```python
# Write
with open("todos.json", 'w') as f:
    f.write("hello")

# Read
with open("todos.json", 'r') as f:
    content = f.read()

# Append
with open("todos.json", 'a') as f:
    f.write("more")
```

**`with` statement = context manager:**
- Automatically close file after block selesai
- Safer than manual `f.close()`
- Best practice di Python

**File modes:**
- `'r'` - Read (default)
- `'w'` - Write (overwrite)
- `'a'` - Append
- `'x'` - Create (error if exists)

---

### 2. **JSON Format**
```python
import json

# Python dict → JSON string
data = {"name": "John", "age": 30, "tasks": [1, 2, 3]}
json_string = json.dumps(data)
# Result: '{"name": "John", "age": 30, "tasks": [1, 2, 3]}'

# Save to file
with open("data.json", 'w') as f:
    json.dump(data, f, indent=2)

# Read from file
with open("data.json", 'r') as f:
    data = json.load(f)
```

**JSON vs Python:**
- `json.dumps()` → string
- `json.dump()` → file
- `json.loads()` → string → dict
- `json.load()` → file → dict

**Why JSON?**
- Human readable
- Language independent
- Easy to parse/serialize

---

### 3. **List Comprehensions**
```python
# Traditional way
new_list = []
for item in old_list:
    if item > 5:
        new_list.append(item * 2)

# List comprehension (same result, cleaner)
new_list = [item * 2 for item in old_list if item > 5]

# Delete completed todos
incomplete_todos = [todo for todo in todos if not todo["completed"]]
```

**Syntax:**
```
[expression for item in list if condition]
```

**Keuntungan:**
- More concise
- Slightly faster
- More Pythonic

---

### 4. **Dictionary Data Structure**
```python
todo = {
    "id": 1,
    "task": "Learn Python",
    "completed": False,
    "created_at": "2026-08-18 10:30:00"
}

# Access
print(todo["task"])  # "Learn Python"

# Modify
todo["completed"] = True

# Add new key
todo["priority"] = "high"

# Check if key exists
if "task" in todo:
    print("Found!")
```

**vs List:**
- List = ordered by index
- Dict = key-value pairs, access by key

---

### 5. **Datetime Module**
```python
from datetime import datetime

# Current date and time
now = datetime.now()

# Format as string
formatted = now.strftime("%Y-%m-%d %H:%M:%S")
# Output: "2026-08-18 14:30:45"

# Timestamp
timestamp = now.timestamp()
```

**Format codes:**
- `%Y` - 4-digit year
- `%m` - Month (01-12)
- `%d` - Day (01-31)
- `%H` - Hour (00-23)
- `%M` - Minute (00-59)
- `%S` - Second (00-59)

---

### 6. **os Module - File Operations**
```python
import os

# Check if file exists
if os.path.exists("todos.json"):
    print("File found!")

# Get file size
size = os.path.getsize("todos.json")

# Remove file
os.remove("todos.json")

# Create directory
os.makedirs("data/", exist_ok=True)
```

---

## 🔍 Code Walkthrough

### Part 1: Load & Save Functions
```python
def load_todos():
    if os.path.exists(TODO_FILE):
        try:
            with open(TODO_FILE, 'r') as f:
                return json.load(f)  # Load JSON from file
        except json.JSONDecodeError:
            print("File corrupted")
            return []
    return []  # If file doesn't exist

def save_todos(todos):
    with open(TODO_FILE, 'w') as f:
        json.dump(todos, f, indent=2)  # Save as formatted JSON
```

**Flow:**
1. Check if file exists
2. If yes, try load JSON
3. If error, return empty list
4. If no file, return empty list

---

### Part 2: Add Todo Function
```python
def add_todo(todos, task):
    todo_item = {
        "id": len(todos) + 1,
        "task": task,
        "completed": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    todos.append(todo_item)
    return todos
```

**Create todo dict:**
- `id` = next ID (length + 1)
- `task` = user input
- `completed` = default False
- `created_at` = current datetime formatted

---

### Part 3: Delete Completed (List Comprehension)
```python
def delete_all_completed(todos):
    before_count = len(todos)
    todos = [todo for todo in todos if not todo["completed"]]
    after_count = len(todos)
    deleted_count = before_count - after_count
    return todos
```

**List comprehension:**
- `[todo for todo in todos if not todo["completed"]]`
- Keep only todos yang completed = False
- Return baru list tanpa completed todos

---

### Part 4: Main Loop
```python
while True:
    display_menu()
    choice = input("Choose: ").strip()
    
    if choice == "0":
        break
    elif choice == "1":
        view_todos(todos)
    elif choice == "2":
        task = input("Enter todo: ").strip()
        todos = add_todo(todos, task)
        save_todos(todos)
    # ... etc
```

---

## 📝 Example Output

```
============================================================
       Welcome to Todo List Application!
============================================================

============================================================
               📝 TODO LIST APPLICATION
============================================================
1. View All Todos
2. Add New Todo
3. Mark Todo as Complete
4. Delete Todo
5. Delete All Completed
0. Exit
============================================================
Choose option (0-5): 2
Enter new todo: Learn Python List Comprehensions
✅ Todo added: Learn Python List Comprehensions
✅ Todos saved!

Choose option (0-5): 2
Enter new todo: Practice JSON file I/O
✅ Todo added: Practice JSON file I/O
✅ Todos saved!

Choose option (0-5): 1

============================================================
               📋 YOUR TODOS
============================================================
⬜ [1] Learn Python List Comprehensions
   Created: 2026-08-18 14:30:45

⬜ [2] Practice JSON file I/O
   Created: 2026-08-18 14:31:12

```

---

## 💡 Common Mistakes

### ❌ Mistake 1: File not closed properly
```python
# WRONG
f = open("todos.json")
data = json.load(f)
# Forgot to close!

# CORRECT
with open("todos.json") as f:
    data = json.load(f)
# File automatically closed
```

### ❌ Mistake 2: JSON decode error not handled
```python
# WRONG
with open("todos.json") as f:
    todos = json.load(f)  # Crash if corrupted

# CORRECT
try:
    with open("todos.json") as f:
        todos = json.load(f)
except json.JSONDecodeError:
    todos = []
```

### ❌ Mistake 3: Not saving after modifications
```python
# WRONG
todos = add_todo(todos, "task")
# Forgot save_todos()! Changes lost after program exit

# CORRECT
todos = add_todo(todos, "task")
save_todos(todos)  # Persist to file
```

---

## 🎬 Video Script (45 detik)

**Hook (0-3s):** "Hari 4! Bikin Todo List yang Save ke File! 📝"

**Preview (3-8s):** [Show adding todos and viewing list]

**Code (8-28s):**
- "File I/O dengan `with` statement"
- "JSON format untuk data storage"
- "List comprehensions untuk filtering"
- "Dictionary untuk structured data"

**Demo (28-43s):** [Add 3 todos, mark one complete, view list, delete completed]

**CTA (43-45s):** "Day 5: Password Generator! Follow! 👇"

---

## 🧪 Test Cases

```
Test 1: Add todo → saved to file ✓
Test 2: Restart program → todos still there ✓
Test 3: Mark complete → status changes ✓
Test 4: Delete todo → removed from list ✓
Test 5: Delete all completed → only removes completed ✓
Test 6: Empty task input → rejected ✓
Test 7: Invalid todo ID → error message ✓
```

---

**Key Learning:** Data persistence = foundation untuk real applications! Day 5-7 akan build on this!
