import os
parts = []
parts.append("Your ex just texted ")
parts.append("'we need to talk'; ")
parts.append("at 3%, ")
parts.append("I have chosen ")
parts.append("death.")
entry = "".join(parts)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(entry)
print(entry)
