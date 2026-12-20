raw_temps = [22.5, "ERR", 18.0, None, 30.2, "ERR", 0.0]

result = [round(temp * 1.8 + 32, 1) for temp in raw_temps if isinstance(temp, (int, float))]

print(result)