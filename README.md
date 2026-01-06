# Online Paging Algorithms: LRU vs LRU-SC

## 📌 Overview
This project implements and compares two **online caching (paging) algorithms**:

- **LRU (Least Recently Used)**
- **LRU-SC (Least Recently Used with Second Chance)**

The system allows users to experiment with different cache sizes and request sequences, visualize cache performance, and observe detailed execution traces.  
The project is built using **FastAPI**, **Bootstrap**, and **Chart.js**.

---

## 🎯 Objectives
- Implement classical **online paging algorithms**
- Compare LRU and LRU-SC using:
  - Cache hits and misses
  - Hit/Miss ratios
- Visualize performance across varying cache sizes
- Provide clear, step-by-step execution traces
- Handle large cache ranges efficiently using **pagination**

---

## 🧠 Algorithms Implemented

### 1. LRU (Least Recently Used)
- Evicts the page that was least recently accessed
- Uses only **recency** information
- Commonly used in operating systems and caching systems

### 2. LRU-SC (LRU with Second Chance)
- Enhances LRU by giving frequently accessed pages a **second chance**
- Balances **recency + limited frequency**
- Reduces premature eviction of important pages
- Fully **online** (no future knowledge required)

---

## 🏗️ Project Architecture

LRUAlgo/
│
├── app/
│ ├── main.py # FastAPI server
│ ├── simulator.py # Simulation and trace generation
│
├── algorithms/
│ ├── lru.py # LRU implementation
│ ├── lru_sc.py # LRU-SC implementation
│
├── templates/
│ └── index.html # UI (Bootstrap + Chart.js)
│
├── static/ # Static assets (if any)
├── README.md
└── requirements.txt


---

## 🖥️ User Interface Features
- Input:
  - Minimum cache size
  - Maximum cache size
  - URL/page request sequence
- Side-by-side comparison of **LRU vs LRU-SC**
- Bar charts (Hits vs Misses) for each cache size
- Line chart showing **Hit Ratio vs Cache Size**
- Expandable **execution traces**
- **Pagination** to support large cache ranges (e.g. 1–5000)

---

## 📊 Metrics Used
- Cache Hits
- Cache Misses
- Hit Ratio
- Miss Ratio

---

## 🧪 Example Trace Output
Request a → ❌ Cache Miss → Added a → Cache = ['a']
Request b → ❌ Cache Miss → Added b → Cache = ['a', 'b']
Request a → ✅ Cache Hit → Moved to most recent → Cache = ['b', 'a']


This makes the algorithm behavior easy to understand for academic evaluation.

---

## 🚀 How to Run the Project

### 1️⃣ Install dependencies
```bash
pip install -r requirements.txt

### 2️⃣ Start the FastAPI server
uvicorn app.main:app --reload

3️⃣ Open in browser
http://127.0.0.1:8000


👨‍💻 Authors
Zain Aleem 
Khalil Ahmed 
Mubashir Ali 
Haroon 
Ali Ahmed