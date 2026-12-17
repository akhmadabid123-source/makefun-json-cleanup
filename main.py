# Emits the judged Node.js cleanup program as entry text.
import os

# The entry is a Node.js 22 standard-library program, judged as code text:
# stdin JSON array -> keep first record per id -> sort by numeric id asc
# (negatives numerically) -> stdout JSON array, every field preserved.
ENTRY = """const fs=require('fs');
const rows=JSON.parse(fs.readFileSync(0,'utf8'));
const seen=new Map();
for(const r of rows) if(!seen.has(r.id)) seen.set(r.id,r);
const out=[...seen.values()].sort((a,b)=>a.id-b.id);
process.stdout.write(JSON.stringify(out));
"""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
