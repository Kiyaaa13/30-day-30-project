# JavaScript Days 14-20 Master Cheatsheet

## 🟨 Day 14: Weather App

**Concept:** Fetch API + JSON parsing

```javascript
fetch('https://api.openweathermap.org/data/2.5/weather?q=London&appid=YOUR_KEY')
  .then(res => res.json())
  .then(data => {
    console.log(`Temperature: ${data.main.temp}°C`);
    console.log(`Weather: ${data.weather[0].main}`);
  })
  .catch(err => console.error('Error:', err));
```

**Key Topics:**
- `.fetch()` for HTTP requests
- `.then()/.catch()` promise handling
- Destructuring: `const {temp} = data.main`
- DOM update with weather data
- Error handling

---

## 🟨 Day 15: Calculator with History

**Concept:** LocalStorage + DOM state management

```javascript
// Store calculations
const history = JSON.parse(localStorage.getItem('calc_history')) || [];

function saveCalc(expression, result) {
  history.push({expression, result, date: new Date()});
  localStorage.setItem('calc_history', JSON.stringify(history));
  displayHistory();
}

function displayHistory() {
  const historyList = document.getElementById('history');
  historyList.innerHTML = history.map(h => 
    `<li>${h.expression} = ${h.result}</li>`
  ).join('');
}
```

**Key Topics:**
- localStorage for persistence
- `.map()` for array transformation
- Template literals
- Event listeners for calculator buttons
- Display/hide history

---

## 🟨 Day 16: Timer & Stopwatch

**Concept:** setInterval + time manipulation

```javascript
let seconds = 0;
let timerInterval;

function startTimer() {
  timerInterval = setInterval(() => {
    seconds++;
    updateDisplay(seconds);
  }, 1000);
}

function stopTimer() {
  clearInterval(timerInterval);
}

function updateDisplay(secs) {
  const mins = Math.floor(secs / 60);
  const secs_rem = secs % 60;
  document.getElementById('time').textContent = 
    `${mins}:${secs_rem.toString().padStart(2, '0')}`;
}
```

**Key Topics:**
- `setInterval()` for repeating actions
- `clearInterval()` to stop
- `Math.floor()` and modulo operator
- `.padStart()` for formatting
- Pause/Resume functionality

---

## 🟨 Day 17: Memory Game

**Concept:** Array shuffle + game logic

```javascript
// Shuffle array
function shuffle(array) {
  return [...array].sort(() => Math.random() - 0.5);
}

// Game logic
let cards = shuffle([...pairs, ...pairs]); // [1,2,3,1,2,3]
let flipped = [];
let matched = 0;

function clickCard(index) {
  if (flipped.length < 2) {
    flipped.push(index);
    showCard(index);
    
    if (flipped.length === 2) {
      if (cards[flipped[0]] === cards[flipped[1]]) {
        matched++;
      }
      setTimeout(hideCards, 1000);
    }
  }
}
```

**Key Topics:**
- Array shuffling algorithm
- Spread operator `[...array]`
- Game state management
- setTimeout for timing
- Win condition detection

---

## 🟢 Day 18: Pomodoro Timer

**Advanced version of Day 16:**
- Work (25min) ↔ Break (5min) states
- Notifications when done
- Pause/Resume/Reset
- Progress visualization

**Key Code:**
```javascript
const WORK_TIME = 25 * 60;  // 25 minutes
const BREAK_TIME = 5 * 60;  // 5 minutes

let timeLeft = WORK_TIME;
let isWorking = true;

function completeSession() {
  if (isWorking) {
    showNotification('Work complete! Take a break.');
    isWorking = false;
    timeLeft = BREAK_TIME;
  } else {
    showNotification('Break over! Back to work!');
    isWorking = true;
    timeLeft = WORK_TIME;
  }
}
```

---

## 🟢 Day 19: Chat App (WebSockets)

**Concept:** Real-time bidirectional communication

```javascript
// Client-side with Socket.io
const socket = io();

// Emit message
function sendMessage(msg) {
  socket.emit('message', {
    user: currentUser,
    text: msg,
    timestamp: new Date()
  });
}

// Receive message
socket.on('message', (data) => {
  addMessageToUI(data);
});

socket.on('user_joined', (user) => {
  console.log(`${user} joined!`);
});
```

**Key Topics:**
- WebSocket connections
- socket.io library
- Events: emit/on
- Real-time updates
- User presence

---

## 🟢 Day 20: Photo Gallery with Filters

**Concept:** Canvas API + Image manipulation

```javascript
const canvas = document.getElementById('canvas');
const ctx = canvas.getContext('2d');

function applyFilter(img, filterType) {
  const imageData = ctx.getImageData(0, 0, canvas.width, canvas.height);
  const data = imageData.data;
  
  if (filterType === 'grayscale') {
    for (let i = 0; i < data.length; i += 4) {
      const avg = (data[i] + data[i+1] + data[i+2]) / 3;
      data[i] = data[i+1] = data[i+2] = avg;
    }
  }
  
  ctx.putImageData(imageData, 0, 0);
}
```

**Key Topics:**
- Canvas API
- getImageData() & putImageData()
- Pixel manipulation
- Filter effects (grayscale, blur, etc)
- Image upload/preview

---

## 📊 JavaScript Learning Path Summary

| Day | Project | Difficulty | Key Skill |
|-----|---------|-----------|-----------|
| 11 | Todo App | ⭐ | DOM + localStorage |
| 12 | Color Picker | ⭐ | Input events + color conversion |
| 13 | Quiz Game | ⭐ | Arrays of objects + state |
| 14 | Weather App | ⭐⭐ | Fetch API + async |
| 15 | Calculator | ⭐⭐ | State management |
| 16 | Timer | ⭐⭐ | setInterval + formatting |
| 17 | Memory Game | ⭐⭐ | Game logic + shuffling |
| 18 | Pomodoro | ⭐⭐⭐ | State machine + notifications |
| 19 | Chat App | ⭐⭐⭐ | WebSockets + real-time |
| 20 | Photo Gallery | ⭐⭐⭐ | Canvas API + filters |

---

## 💡 Quick Setup Template

```html
<!DOCTYPE html>
<html>
<head>
  <meta charset="UTF-8">
  <title>Day X</title>
  <style>
    body { font-family: Arial; }
  </style>
</head>
<body>
  <!-- HTML here -->
  
  <script>
    // JavaScript here
  </script>
</body>
</html>
```

---

## 🛠️ Common Libraries

```html
<!-- Fetch API (built-in) -->
fetch(url).then(res => res.json())

<!-- Socket.io (WebSockets) -->
<script src="https://cdn.socket.io/4.5.4/socket.io.min.js"></script>

<!-- For advanced: Three.js, Babylon.js, etc -->
```
