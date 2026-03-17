import chime
import time


chime.theme('material')

print("Starting countdown...")
for i in range(5, 0, -1):
    time.sleep(1)
    print(i)

chime.warning(sync=True)

# All the themes in chime:
# ['big-sur', 'chime', 'mario', 'material', 'pokemon', 'sonic', 'zelda']

# | Setting             | Meaning                         |
# | ------------------- | ------------------------------- |
# | `sync=True`         | wait until sound finishes       |
# | `sync=False`        | play sound while code continues |
# | `raise_error=True`  | crash if something goes wrong   |
# | `raise_error=False` | just warn and continue          |
