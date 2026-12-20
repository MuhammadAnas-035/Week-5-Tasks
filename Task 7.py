players = [
    ("Aria", 88, True),
    ("Kael", 95, False),
    ("Zane", 91, True),
    ("Mira", 76, True),
    ("Lyra", 99, True),
    ("Dax", 84, True)
]

active = [p for p in players if p[2]]

sorted_players = sorted(active, key=lambda p: p[1], reverse=True)

result = [f"Rank {i+1}: {name} ({score})"
          for i, (name, score, status) in enumerate(sorted_players[:3])]

print(result)