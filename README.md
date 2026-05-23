# Patient Health Record Symmetry Analysis

## Problem
This project checks whether a patient's health record is symmetrical.

The health record is stored as a singly linked list. Each node contains one health metric value, such as blood sugar level or heart rate.

A record is symmetrical if the values read the same forward and backward.

Example:

90 → 100 → 100 → 90

This is symmetrical.

## Clarifying Questions
1. Can the health metric values be integers or floats?
2. Should an empty health record count as symmetrical?
3. Can the linked list contain duplicate values?
4. Should the original linked list be restored after checking symmetry?
5. Are negative values possible, or only positive health readings?

## Diagram

### Original Linked List

HEAD
 ↓
90 → 100 → 100 → 90 → None

---

### Step 1: Find the Middle

slow pointer and fast pointer move through the list

           slow
             ↓
90 → 100 → 100 → 90 → None

---

### Step 2: Reverse Second Half

First Half:
90 → 100

Reversed Second Half:
90 → 100

---

### Step 3: Compare Values

90 == 90 ✔

100 == 100 ✔

Result: Symmetrical Health Record (Palindrome)


## Approach
I use the fast and slow pointer technique.

1. Find the middle of the linked list.
2. Reverse the second half of the linked list.
3. Compare the first half with the reversed second half.
4. If all values match, return true.
5. If any values do not match, return false.

## Time and Space Complexity
Time Complexity: O(n)

The algorithm visits the linked list a small number of times.

Space Complexity: O(1)

The solution reverses the second half of the list in place, so it does not need extra arrays or stacks.

## Test Cases

### Normal Cases
1. Even symmetric list: [90, 100, 100, 90] → True
2. Odd symmetric list: [80, 95, 110, 95, 80] → True
3. Not symmetric list: [70, 85, 95, 100] → False

### Edge Cases
1. Empty list: [] → True
2. Single node: [120] → True
3. Two different values: [100, 110] → False

## How to Run Tests

```bash
python -m unittest test_health_record.py
```