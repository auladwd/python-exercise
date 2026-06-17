# Python Labs Solution Documentation

## Lab 1: Smart Survey Onboarding Engine

- Used `input()` to collect user data
- Converted age using `int()`
- Applied conditional logic:
  - <18 → Guest
  - ≥18 + Developer → Admin
  - ≥18 Non-dev → Executive

- Used f-string for output

---

## Lab 2: Multi-Cluster IP Audit Tool

- Used dictionary to store config
- Counted active nodes using loop
- Calculated utilization:

  ```
  utilization = (active_nodes / total_slots) * 100
  ```

- Printed formatted summary

---

## Lab 3: Deployment Budget Optimizer

- Created function with parameters
- Calculated cost:

  ```
  cost = instance * rate * 720
  ```

- Compared with budget
- Returned formatted string with result

---

## Lab 4: Profile Text Normalization

- Loop through list
- Used:
  - `.strip()` → remove spaces
  - `.lower()` → normalize case

- Stored results in new list

---

## Lab 5: System Alert Evaluator

- Used boolean logic:

  ```
  should_alert = (not is_active) or (cpu > 90 and is_production)
  ```

- Printed alert or safe message

---

## Conclusion

These labs demonstrate:

- Input handling
- Conditional logic
- Functions
- Loops and data structures
- String manipulation
- Boolean logic
