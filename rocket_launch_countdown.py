import chime
import time

chime.theme("material")
for i in range(5, 0, -1):
    print(f"T-{i}")
    chime.warning()
    time.sleep(1)

chime.success(sync=True)