# Day 4: Todo List CLI - Complete Code
# Bahasa: Python
# Tingkat: Intermediate
# Waktu: 45-60 menit

import json
import os
from datetime import datetime

TODO_FILE = "todos.json"


def load_todos():
    """Load todos dari file JSON"""
    if os.path.exists(TODO_FILE):
        try:
            with open(TODO_FILE, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError:
            print("⚠️  File corrupted, starting fresh")
            return []
    return []


def save_todos(todos):
    """Save todos ke file JSON"""
    with open(TODO_FILE, 'w') as f:
        json.dump(todos, f, indent=2)
    print("✅ Todos saved!")


def add_todo(todos, task):
    """Add todo baru"""
    todo_item = {
        "id": len(todos) + 1,
        "task": task,
        "completed": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }
    todos.append(todo_item)
    print(f"✅ Todo added: {task}")
    return todos


def view_todos(todos):
    """Display semua todos"""
    if not todos:
        print("\n📭 No todos yet! Add one to get started.")
        return
    
    print("\n" + "=" * 60)
    print("               📋 YOUR TODOS")
    print("=" * 60)
    
    for todo in todos:
        status = "✅" if todo["completed"] else "⬜"
        task = todo["task"]
        task_id = todo["id"]
        created = todo["created_at"]
        
        print(f"{status} [{task_id}] {task}")
        print(f"   Created: {created}")
        print()


def mark_complete(todos, todo_id):
    """Mark todo as completed"""
    for todo in todos:
        if todo["id"] == todo_id:
            todo["completed"] = True
            print(f"✅ Marked complete: {todo['task']}")
            return todos
    
    print(f"❌ Todo with ID {todo_id} not found")
    return todos


def delete_todo(todos, todo_id):
    """Delete todo dari list"""
    for i, todo in enumerate(todos):
        if todo["id"] == todo_id:
            deleted_task = todo["task"]
            todos.pop(i)
            print(f"🗑️  Deleted: {deleted_task}")
            return todos
    
    print(f"❌ Todo with ID {todo_id} not found")
    return todos


def display_menu():
    """Display menu options"""
    print("\n" + "=" * 60)
    print("               📝 TODO LIST APPLICATION")
    print("=" * 60)
    print("1. View All Todos")
    print("2. Add New Todo")
    print("3. Mark Todo as Complete")
    print("4. Delete Todo")
    print("5. Delete All Completed")
    print("0. Exit")
    print("=" * 60)


def get_valid_input(prompt, input_type=str):
    """Helper function untuk validasi input"""
    while True:
        try:
            user_input = input(prompt)
            if input_type == int:
                return int(user_input)
            return user_input
        except ValueError:
            print(f"❌ Invalid input! Please enter a valid {input_type.__name__}")


def delete_all_completed(todos):
    """Delete semua completed todos"""
    before_count = len(todos)
    todos = [todo for todo in todos if not todo["completed"]]
    after_count = len(todos)
    
    deleted_count = before_count - after_count
    if deleted_count > 0:
        print(f"🗑️  Deleted {deleted_count} completed todos")
    else:
        print("ℹ️  No completed todos to delete")
    
    return todos


def main():
    """Main application loop"""
    
    todos = load_todos()
    
    print("=" * 60)
    print("       Welcome to Todo List Application!")
    print("=" * 60)
    
    while True:
        display_menu()
        choice = get_valid_input("Choose option (0-5): ").strip()
        
        if choice == "0":
            print("\nGoodbye! 👋")
            break
        
        elif choice == "1":
            view_todos(todos)
        
        elif choice == "2":
            task = input("Enter new todo: ").strip()
            if task:
                todos = add_todo(todos, task)
                save_todos(todos)
            else:
                print("❌ Todo cannot be empty!")
        
        elif choice == "3":
            view_todos(todos)
            if todos:
                todo_id = get_valid_input("Enter todo ID to mark complete: ", int)
                todos = mark_complete(todos, todo_id)
                save_todos(todos)
        
        elif choice == "4":
            view_todos(todos)
            if todos:
                todo_id = get_valid_input("Enter todo ID to delete: ", int)
                todos = delete_todo(todos, todo_id)
                save_todos(todos)
        
        elif choice == "5":
            todos = delete_all_completed(todos)
            save_todos(todos)
        
        else:
            print("❌ Invalid option! Choose 0-5")


if __name__ == "__main__":
    main()
