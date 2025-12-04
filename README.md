# Secret Santa Generator 🎅🎁

A small Python script to generate Secret Santa pairings with the following rules:

- Everyone gives **one** gift and receives **one** gift.
- **No one** can gift to themselves.
- **Couples cannot gift to each other**.
- The script keeps a **history file** and ensures that the **same giver -> receiver pair never repeats** across years.
- You see the full list (you’re the organizer), and the script **asks for confirmation before saving** the result.

---

## ⚡ How to run 

Clone:
```bash
git clone https://github.com/P-ict0/SecretSanta.git
```

Open `secret_santa.py` and edit these sections at the top:

```python
PEOPLE = [
    "Daniel",
    "Emma",
    "Lucas",
    "Sofia",
    "Mateo",
    "Olivia",
    "David",
    "Laura",
]

COUPLES = [
    ("Daniel", "Emma"),
    ("Lucas", "Sofia"),
    ("Mateo", "Olivia"),
    ("David", "Laura"),
]
```

Run the script:
```bash
python secret_santa.py
```
