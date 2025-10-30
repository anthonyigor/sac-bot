import time
import threading
import random
from sac_api import checar_postos
from telegram_bot import start_telegram_bot


def loop_verificacao():
    while True:
        print("🔍 Verificando datas...")
        checar_postos()
        delay = random.randint(240, 420)  # 4 a 7 min
        time.sleep(delay)

if __name__ == "__main__":
    threading.Thread(target=loop_verificacao).start()
    start_telegram_bot()
