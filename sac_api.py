import requests
from telegram_bot import bot, CHAT_ID_SEGURO
import time

def ler_token():
    with open("token.txt", "r") as f:
        return f.read().strip()

postos_ids = {
    "1565": "SAC Barra",
    "1570": "SAC Comércio",
    "1572": "SAC Liberdade",
    "1578": "SAC Salvador Shopping",
    "3883": "SAC Uruguai",
    "1575": "SAC Periperi",
    "3914": "UP DPT Pituaçu",
    "3170": "SAC Pituaçu",
    "1574": "SAC Pau da Lima",
    "1567": "SAC Cajazeiras",
    "1566": "SAC Bela Vista",
    "1970": "SAC Shopping da Bahia"
}

def checar_postos():
    token = ler_token()
    headers = {
        "Authorization": f"Bearer {token}"
    }

    erro_401 = False

    for posto_id, nome_posto in postos_ids.items():
        try:
            url = f"https://servicosaocidadao.ba.gov.br/api/agendamento/v3/servicos/2158/etapas/13781/postos/{posto_id}/datas"
            res = requests.get(url, headers=headers)

            if res.status_code == 401:
                erro_401 = True
                continue

            if res.ok:
                datas = res.json()

                print(f'{nome_posto}: {datas}')

                if len(datas) > 0:
                    bot.send_message(CHAT_ID_SEGURO, f"✅ Vagas no posto {nome_posto}: {datas}")
        except Exception as e:
            print(f"Erro ao consultar posto {posto_id}: {e}")

        time.sleep(5)

    if erro_401:
        bot.send_message(CHAT_ID_SEGURO, "⚠️ Token expirado! Envie o novo token aqui no chat.")
