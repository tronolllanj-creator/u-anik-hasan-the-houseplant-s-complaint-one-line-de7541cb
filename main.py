# houseplant-complaint: one thirsty-plant text, written to entry.txt.
import os

output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
os.makedirs(output_dir, exist_ok=True)
file_path = os.path.join(output_dir, 'entry.txt')

with open(file_path, 'w', encoding='utf-8', newline='') as f:
    f.write("You charged your phone every night this week. My leaves are crisp, and I got nothing.")
