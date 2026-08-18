# Day 12: Color Picker - Cheatsheet + Code

## 📝 Code (Embedded in index.html)

```html
<!-- Colors: RGB input + live preview -->
<input type="range" id="red" min="0" max="255"> Red
<input type="range" id="green" min="0" max="255"> Green
<input type="range" id="blue" min="0" max="255"> Blue

<div id="color-box"></div>
<p id="color-code">#000000</p>

<script>
function updateColor() {
  const r = parseInt(red.value);
  const g = parseInt(green.value);
  const b = parseInt(blue.value);
  
  const hex = '#' + [r, g, b].map(x => {
    const hex = x.toString(16);
    return hex.length === 1 ? '0' + hex : hex;
  }).join('').toUpperCase();
  
  document.getElementById('color-box').style.backgroundColor = hex;
  document.getElementById('color-code').textContent = hex;
}

document.querySelectorAll('input').forEach(input => {
  input.addEventListener('input', updateColor);
});
</script>
```

## 🎯 Key Concepts

- `input type="range"` - Slider element
- `addEventListener('input', func)` - Real-time input changes
- RGB → HEX conversion
- `toString(16)` - Convert decimal to hex
- String methods: `.padStart()`, `.toUpperCase()`

## 💡 Video

1. "Day 12: Color Picker dengan RGB sliders! 🎨" (2s)
2. [Demo: drag sliders] (10s)
3. "Real-time color update + HEX code" (13s)
4. [Show output] (5s)

---

# Day 13: Quiz Game - Cheatsheet

## 📝 Key Code Pattern

```javascript
const questions = [
  { q: "What is 2+2?", options: ["3", "4", "5"], correct: 1 },
  { q: "Capital of France?", options: ["London", "Paris", "Berlin"], correct: 1 },
];

let score = 0;
let currentQ = 0;

function displayQuestion() {
  const q = questions[currentQ];
  // Show question + options
  // On click → check answer
  // Next question
}
```

## 🎯 Key Concepts

- Array of objects for questions
- Dynamic HTML generation
- Score tracking
- Validation of answers
- Results display

## 💡 Video

1. "Day 13: Quiz Game! Test your knowledge! 🎓" (2s)
2. [Demo: answer questions] (10s)
3. "Array of objects + score tracking" (13s)
4. [Show final score] (5s)
