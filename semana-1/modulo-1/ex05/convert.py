num_str = "42"

print("Valor original " + num_str + " " + str(num_str.__class__))
print("Como int " + str(int(num_str)) + " " + str(int(num_str).__class__))
print("Como float " + str(float(num_str)) + " " + str(float(num_str).__class__))
print("Como bool " + str(num_str.isdigit()) + " " + str(num_str.isdigit().__class__))