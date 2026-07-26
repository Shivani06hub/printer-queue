\# 🖨️ Printer Queue System



A simple \*\*Queue-based simulation\*\* of a printer job manager, built in Python using `collections.deque`.



\## 📌 Concept



A printer queue works on \*\*FIFO (First In First Out)\*\* principle — the first job submitted is the first one printed, just like a real print spooler.



\## ✨ Features



Each print job stores:

\- \*\*Job ID\*\* (auto-generated)

\- \*\*User Name\*\*

\- \*\*Number of Pages\*\*



\### Operations

| Operation | Description |

|---|---|

| \*\*Add Job\*\* | Adds a new print job to the end of the queue |

| \*\*Print Next Job\*\* | Removes and processes the job at the front of the queue |

| \*\*View Queue\*\* | Displays all pending jobs in order |

| \*\*Cancel Job\*\* | Removes a specific job from the queue using its Job ID |



\## 🚀 How to Run



```bash

python printer\\\_queue.py

```



You'll see a menu-driven interface:



```

========= PRINTER QUEUE SYSTEM =========

1\\. Add Job

2\\. Print Next Job

3\\. View Queue

4\\. Cancel Job

5\\. Exit

=========================================

```



\## 🧠 Data Structure Used



\- \*\*Queue\*\* implemented via Python's `collections.deque` for O(1) append and popleft operations (more efficient than using a plain list).



\## 📂 Example Usage



```

Enter your choice (1-5): 1

Enter user name: Shivani

Enter number of pages: 10

✅ Job added: Job #1 | User: Shivani | Pages: 10



Enter your choice (1-5): 3

\\--- Current Print Queue ---

1\\. Job #1 | User: Shivani | Pages: 10

\\----------------------------

```



\## 🛠️ Tech Stack

\- Python 3



\---

\*Built as part of DSA practice — Queue implementation.\*

