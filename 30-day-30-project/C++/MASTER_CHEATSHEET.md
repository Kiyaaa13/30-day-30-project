# C++ Days 21-30 Master Cheatsheet

## 🔧 Day 21: Number Guessing Game

**Similar to Python Day 2, but in C++**

```cpp
#include <iostream>
#include <cstdlib>
#include <ctime>
using namespace std;

int main() {
    srand(time(0));
    int secret = rand() % 100 + 1;
    int guess = 0;
    int attempts = 0;
    
    while (guess != secret) {
        cout << "Guess a number (1-100): ";
        cin >> guess;
        attempts++;
        
        if (guess < secret) cout << "Too small!\n";
        else if (guess > secret) cout << "Too big!\n";
        else cout << "Correct! Attempts: " << attempts << "\n";
    }
    
    return 0;
}
```

**Key Topics:**
- `#include` for libraries
- `cout`/`cin` for I/O
- `srand()`/`rand()` for randomness
- Loops and conditionals
- Input validation

---

## 🔧 Day 22: Bubble Sort

**Sorting algorithm implementation**

```cpp
#include <iostream>
#include <vector>
using namespace std;

void bubbleSort(vector<int>& arr) {
    int n = arr.size();
    for (int i = 0; i < n - 1; i++) {
        for (int j = 0; j < n - i - 1; j++) {
            if (arr[j] > arr[j + 1]) {
                // Swap
                int temp = arr[j];
                arr[j] = arr[j + 1];
                arr[j + 1] = temp;
            }
        }
    }
}

int main() {
    vector<int> numbers = {64, 34, 25, 12, 22, 11, 90};
    bubbleSort(numbers);
    
    for (int num : numbers) cout << num << " ";
    return 0;
}
```

**Key Topics:**
- `vector` container
- Nested loops (O(n²))
- Swapping variables
- Pass-by-reference `&`

---

## 🔧 Day 23: Palindrome Checker

**String manipulation**

```cpp
#include <iostream>
#include <string>
#include <cctype>
using namespace std;

bool isPalindrome(string s) {
    // Remove non-alphanumeric, convert to lowercase
    string cleaned = "";
    for (char c : s) {
        if (isalnum(c)) {
            cleaned += tolower(c);
        }
    }
    
    // Check if same forwards and backwards
    string reversed = cleaned;
    reverse(reversed.begin(), reversed.end());
    return cleaned == reversed;
}

int main() {
    string input = "A man, a plan, a canal: Panama";
    cout << (isPalindrome(input) ? "Palindrome" : "Not Palindrome") << endl;
    return 0;
}
```

**Key Topics:**
- String manipulation
- `isalnum()`, `tolower()`
- `.reverse()` algorithm
- Character iteration

---

## 🔧 Day 24: File Processing

**Reading/Writing files**

```cpp
#include <iostream>
#include <fstream>
#include <string>
using namespace std;

int main() {
    // Write to file
    ofstream outFile("data.txt");
    outFile << "Hello, World!\n";
    outFile << "Line 2\n";
    outFile.close();
    
    // Read from file
    ifstream inFile("data.txt");
    string line;
    while (getline(inFile, line)) {
        cout << line << endl;
    }
    inFile.close();
    
    return 0;
}
```

**Key Topics:**
- `ifstream` - input file stream
- `ofstream` - output file stream
- `getline()` - read line
- File I/O error checking

---

## 🔧 Day 25: Grade Calculator

**Structs for data organization**

```cpp
#include <iostream>
#include <vector>
using namespace std;

struct Student {
    string name;
    float grades[5];
    
    float average() {
        float sum = 0;
        for (int i = 0; i < 5; i++) sum += grades[i];
        return sum / 5.0;
    }
};

int main() {
    Student s = {"John", {85, 90, 78, 92, 88}};
    cout << s.name << " Average: " << s.average() << endl;
    return 0;
}
```

**Key Topics:**
- `struct` definition
- Member functions
- Arrays within structs
- Data encapsulation

---

## 🔧 Day 26: Linked List

**Pointer-based data structure**

```cpp
#include <iostream>
using namespace std;

struct Node {
    int data;
    Node* next;
};

class LinkedList {
public:
    Node* head = nullptr;
    
    void insert(int value) {
        Node* newNode = new Node{value, nullptr};
        if (!head) {
            head = newNode;
        } else {
            Node* curr = head;
            while (curr->next) curr = curr->next;
            curr->next = newNode;
        }
    }
    
    void display() {
        Node* curr = head;
        while (curr) {
            cout << curr->data << " -> ";
            curr = curr->next;
        }
        cout << "null\n";
    }
};

int main() {
    LinkedList list;
    list.insert(10);
    list.insert(20);
    list.insert(30);
    list.display();  // 10 -> 20 -> 30 -> null
    return 0;
}
```

**Key Topics:**
- Pointers: `*` and `->`
- `new` for dynamic memory
- Classes and methods
- Linked list operations

---

## 🔧 Day 27: Binary Search

**Efficient searching algorithm**

```cpp
#include <iostream>
using namespace std;

int binarySearch(int arr[], int n, int target) {
    int left = 0, right = n - 1;
    
    while (left <= right) {
        int mid = left + (right - left) / 2;
        
        if (arr[mid] == target) return mid;
        else if (arr[mid] < target) left = mid + 1;
        else right = mid - 1;
    }
    
    return -1;  // Not found
}

int main() {
    int arr[] = {1, 3, 5, 7, 9, 11, 13};
    int n = sizeof(arr) / sizeof(arr[0]);
    
    int result = binarySearch(arr, n, 7);
    cout << "Found at index: " << result << endl;
    return 0;
}
```

**Key Topics:**
- Time complexity: O(log n)
- Divide and conquer
- Prerequisites: sorted array

---

## 🟢 Day 28: Hash Table

**Custom hash map implementation**

```cpp
#include <iostream>
#include <vector>
using namespace std;

const int TABLE_SIZE = 10;

class HashTable {
private:
    vector<pair<string, int>> table[TABLE_SIZE];
    
    int hash(string key) {
        int sum = 0;
        for (char c : key) sum += c;
        return sum % TABLE_SIZE;
    }
    
public:
    void insert(string key, int value) {
        int index = hash(key);
        table[index].push_back({key, value});
    }
    
    int search(string key) {
        int index = hash(key);
        for (auto& p : table[index]) {
            if (p.first == key) return p.second;
        }
        return -1;
    }
};

int main() {
    HashTable ht;
    ht.insert("apple", 5);
    ht.insert("banana", 3);
    cout << ht.search("apple") << endl;  // 5
    return 0;
}
```

**Key Topics:**
- Hash function design
- Collision handling
- Time complexity: O(1) average
- Real-world applications

---

## 🟢 Day 29: Graph Traversal (DFS/BFS)

**Advanced data structure**

```cpp
#include <iostream>
#include <vector>
#include <queue>
using namespace std;

class Graph {
    int V;
    vector<int> *adj;
    
    void DFSUtil(int v, vector<bool> &visited) {
        visited[v] = true;
        cout << v << " ";
        for (int u : adj[v]) {
            if (!visited[u]) DFSUtil(u, visited);
        }
    }
    
public:
    Graph(int V) : V(V), adj(new vector<int>[V]) {}
    
    void addEdge(int u, int v) {
        adj[u].push_back(v);
    }
    
    void DFS(int start) {
        vector<bool> visited(V, false);
        DFSUtil(start, visited);
    }
    
    void BFS(int start) {
        vector<bool> visited(V, false);
        queue<int> q;
        q.push(start);
        visited[start] = true;
        
        while (!q.empty()) {
            int v = q.front();
            q.pop();
            cout << v << " ";
            
            for (int u : adj[v]) {
                if (!visited[u]) {
                    visited[u] = true;
                    q.push(u);
                }
            }
        }
    }
};
```

**Key Topics:**
- Adjacency list representation
- DFS (recursion)
- BFS (queue)
- Graph theory basics

---

## 🟢 Day 30: Mini Game Engine

**Combining all concepts: classes, pointers, vectors, logic**

```cpp
#include <iostream>
#include <vector>
using namespace std;

class GameObject {
public:
    int x, y;
    GameObject(int x, int y) : x(x), y(y) {}
    virtual void draw() = 0;
    virtual void update() = 0;
};

class Player : public GameObject {
public:
    Player(int x, int y) : GameObject(x, y) {}
    void draw() override { cout << "Player at (" << x << "," << y << ")\n"; }
    void update() override { /* Game logic */ }
};

class GameEngine {
    vector<GameObject*> objects;
public:
    void addObject(GameObject* obj) { objects.push_back(obj); }
    void render() { for (auto obj : objects) obj->draw(); }
    void tick() { for (auto obj : objects) obj->update(); }
};

int main() {
    GameEngine engine;
    engine.addObject(new Player(10, 10));
    engine.render();
    engine.tick();
    return 0;
}
```

**Key Topics:**
- Inheritance & polymorphism
- Virtual functions
- Game loop pattern
- Memory management

---

## 📊 C++ Learning Path

| Day | Topic | Difficulty | Concept |
|-----|-------|-----------|---------|
| 21 | Game | ⭐ | Basics |
| 22 | Sorting | ⭐ | Algorithms |
| 23 | Strings | ⭐ | String ops |
| 24 | Files | ⭐⭐ | I/O |
| 25 | Structs | ⭐⭐ | Data structures |
| 26 | Pointers | ⭐⭐⭐ | Memory mgmt |
| 27 | Search | ⭐⭐⭐ | Algorithms |
| 28 | Hash | ⭐⭐⭐ | Advanced DS |
| 29 | Graphs | ⭐⭐⭐⭐ | Complex algos |
| 30 | OOP Game | ⭐⭐⭐⭐ | System design |

---

## 🛠️ Compilation & Running

```bash
# Compile
g++ -o program program.cpp

# Run
./program    # Linux/Mac
program.exe  # Windows
```

---

## 📚 Common Libraries

```cpp
#include <iostream>      // I/O
#include <vector>        // Dynamic arrays
#include <string>        // String operations
#include <fstream>       // File I/O
#include <cmath>         // Math functions
#include <algorithm>     // Sorting, searching
#include <queue>         // Queue data structure
#include <stack>         // Stack data structure
```

---

## 💡 Pro Tips

- ✅ Always manage memory: `new` → use → `delete`
- ✅ Use references `&` to avoid copies
- ✅ Const-correctness: `const int* const`
- ✅ Prefer `vector` over raw arrays
- ✅ Use meaningful variable names
- ✅ Test edge cases
