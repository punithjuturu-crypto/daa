# Algorithm Explorer: Delivery Route Planner

A small website that solves one real-world problem, choosing which deliveries to make within limited hours to get the highest total priority (0/1 knapsack), using four algorithmic approaches:

| Approach | Time complexity | Space complexity |
|---|---|---|
| Brute Force | O(2^n * n) | O(n) |
| Greedy | O(n log n) | O(n) |
| Dynamic Programming | O(n * W) | O(n * W) |
| Backtracking | O(2^n) worst case | O(n) |

## Features
- Intro section: what the problem is, why it matters, what the program computes
- Input form with validation and clear error messages (1 to 12 deliveries)
- Four tabs, each with a step-by-step explanation, complexity and the result for your input
- Marks each result as Optimal or Not optimal

## Project structure
```
index.html                      the whole website (HTML + CSS + JavaScript)
python/delivery_route_planner.py   original command-line version of the four algorithms
README.md
```

## Run locally
Open `index.html` in any browser. No install or build step needed.

For the Python version: `python python/delivery_route_planner.py`

## Deploy on GitHub Pages
1. Push this folder to a GitHub repository.
2. Go to Settings, then Pages.
3. Under Source choose "Deploy from a branch", select `main` and `/ (root)`, then Save.
4. After a minute your site is live at `https://<your-username>.github.io/<repo-name>/`.
