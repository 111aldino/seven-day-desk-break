import os

ENTRY = """7-Day Desk Breaks (no equipment, at your desk)

Day 1 - 10:30 a.m.: Neck/shoulders. Shrug to ears, hold 5 sec, drop, x5. Tilt ear to shoulder, hold 15 sec each side. Look far away 20 sec.

Day 2 - 2:00 p.m.: Eyes/breath. Close eyes 10 sec, blink slowly x10. Breathe in 4 counts, out 6, x6. Roll shoulders back x8.

Day 3 - 11:00 a.m.: Back/posture. Sit tall, hands behind head, elbows back, hold 10 sec x3. Seated twist, hold 15 sec each side. Stand tall 20 sec.

Day 4 - 3:00 p.m.: Wrists/chest. Palms together at chest, hold 10 sec x3. Arms wide, squeeze shoulder blades 5 sec x5. Shake hands 10 sec.

Day 5 - 10:00 a.m.: Legs. Ankle circles x10 each way. Feet flat, lift heels x10. March in place 30 sec.

Day 6 - 1:30 p.m.: Reset. Stand, reach overhead 10 sec. Side bend 10 sec each side. Breathe in 4, out 6, x5. Look far 20 sec.

Day 7 - 4:00 p.m.: Review. Repeat a favorite move from each day, 30 sec each. End: 5 slow breaths, gaze far 20 sec, sit tall."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
