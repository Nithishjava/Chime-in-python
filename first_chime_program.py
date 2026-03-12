import chime
import time
# print("Starting...")
# time.sleep(3)
# chime.theme("material")
# chime.success()
# print("Finished")
print(chime.themes())


chime.theme("material")
# chime.info()
# chime.success()
# chime.warning()
# chime.error()
for i in range(3):
    chime.info()
    time.sleep(0.5)
    