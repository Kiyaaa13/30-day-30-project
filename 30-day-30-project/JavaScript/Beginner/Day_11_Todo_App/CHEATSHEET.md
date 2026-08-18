# Day 11: Todo App - Cheatsheet

## 📝 Key Concepts

| Concept | What | Example |
|---------|------|---------|
| `querySelector()` | Select HTML element | `document.querySelector('.btn')` |
| `addEventListener()` | Attach event | `btn.addEventListener('click', func)` |
| `appendChild()` | Add child element | `list.appendChild(item)` |
| `innerHTML` | Set/get HTML | `el.innerHTML = '<div>text</div>'` |
| `classList` | Manage CSS classes | `el.classList.add('active')` |
| `localStorage` | Persist data | `localStorage.setItem('key', value)` |

---

## 🎯 DOM Manipulation Pattern

```javascript
// 1. Select element
const button = document.querySelector('.add-btn');

// 2. Add event
button.addEventListener('click', () => {
  // 3. Modify DOM
  const item = document.createElement('li');
  item.textContent = 'New item';
  list.appendChild(item);
});
```

---

## 💾 LocalStorage API

```javascript
// Save
localStorage.setItem('todos', JSON.stringify(todos));

// Load
const todos = JSON.parse(localStorage.getItem('todos')) || [];

// Clear
localStorage.removeItem('todos');
```

---

## 📋 Todo App Flow

1. Render initial todos from localStorage
2. User input → create new todo
3. Add to DOM + save to localStorage
4. Delete/complete → update DOM + localStorage
5. Reload page → todos still there ✅

---

## 💡 Video (30 sec)

1. "Day 11: Todo App with DOM! ✅" (2s)
2. [Demo: add tasks] (8s)
3. "querySelector + addEventListener + localStorage" (15s)
4. [Show persistence: refresh, todos still there!] (5s)

---

## 🏗️ HTML Structure

```html
<div class="todo-app">
  <input type="text" id="input" placeholder="Add a todo...">
  <button id="add-btn">Add</button>
  <ul id="todo-list"></ul>
</div>
```

---

## 🧪 Test

```
✓ Add todo → appears in list
✓ Refresh page → todo still there  
✓ Delete todo → removed
✓ Mark complete → styled differently
✓ Empty input → rejected
```
