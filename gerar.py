#!/usr/bin/env python3
"""Gera as páginas públicas (privacidade e suporte) dos jogos, em nove idiomas
(pt, en e es aqui; ja, zh, ru, de, fr e it em idiomas.py).
Uso: python3 gerar.py   — depois, git add/commit/push publica no GitHub Pages."""
import json
import os
import idiomas

EMAIL = "idvftecnologia@gmail.com"
COMPANY = "IDVF Tecnologia LTDA"
UPDATED = {"pt": "5 de dezembro de 2026", "en": "December 5, 2026", "es": "5 de diciembre de 2026"}
GAMES = {
    "bandeja-de-gude": {"pt": "Bandeja de Gude", "en": "Marble Tray", "es": "Bandeja de Canicas",
        "saved": {"pt": "o seu recorde, o progresso nas fases, a preferência de som e se a explicação \"Como jogar\" já foi vista",
                  "en": "your record, your level progress, your sound preference and whether the \"How to play\" guide has been seen",
                  "es": "tu récord, el progreso en los niveles, la preferencia de sonido y si ya se mostró la guía \"Cómo jugar\""},
        "howto": {"pt": "Deslize o dedo para inclinar a bandeja. Forme uma linha reta de três ou mais bolinhas da mesma cor para que elas sumam. O botão \"Como jogar\", no canto superior esquerdo, mostra todas as regras.",
                  "en": "Swipe to tilt the tray. Make a straight line of three or more marbles of the same color to clear them. The \"How to play\" button in the top left corner shows all the rules.",
                  "es": "Desliza el dedo para inclinar la bandeja. Forma una línea recta de tres o más canicas del mismo color para que desaparezcan. El botón \"Cómo jugar\", arriba a la izquierda, muestra todas las reglas."}},
    "quinze": {"pt": "Quinze", "en": "Fifteen: Sliding Tiles", "es": "Quince: Piezas Deslizantes",
        "saved": {"pt": "os seus recordes, o progresso nas fases, a preferência de som e a foto que você escolher para montar como quebra-cabeça",
                  "en": "your records, your level progress, your sound preference and the photo you choose to turn into a puzzle",
                  "es": "tus récords, el progreso en los niveles, la preferencia de sonido y la foto que elijas para convertirla en rompecabezas"},
        # o Quinze abre uma foto escolhida pelo jogador, então a frase padrão sobre fotos não vale
        "access": {"pt": "Não acessa câmera, microfone, localização nem contatos. Só abre a foto que você mesmo escolhe no seletor do aparelho; ela é usada apenas dentro do jogo e nunca é enviada a lugar nenhum.",
                   "en": "It does not access the camera, microphone, location or contacts. It only opens the photo you pick yourself in the device's picker; it is used only inside the game and is never sent anywhere.",
                   "es": "No accede a la cámara, el micrófono, la ubicación ni los contactos. Solo abre la foto que tú eliges en el selector del dispositivo; se usa únicamente dentro del juego y nunca se envía a ningún lugar."},
        "howto": {"pt": "Arraste uma peça que esteja na mesma linha ou coluna do espaço vazio. Se ela passar da metade da casa, encaixa; se você soltar antes, ela volta.",
                  "en": "Drag a tile that is in the same row or column as the empty space. Past the half-way point it snaps into place; let go earlier and it slides back.",
                  "es": "Arrastra una pieza que esté en la misma fila o columna del espacio vacío. Si pasa de la mitad de la casilla, encaja; si la sueltas antes, vuelve."}},
}
GAMES["centrum-maze"] = {"pt": "Centrum Maze", "en": "Centrum Maze", "es": "Centrum Maze",
    "saved": {"pt": "os seus recordes de tempo, o progresso nas fases, a preferência de som e o ajuste de nível",
              "en": "your best times, your level progress, your sound preference and the level setting",
              "es": "tus récords de tiempo, el progreso en los niveles, la preferencia de sonido y el ajuste de nivel"},
    # o jogo lê o sensor de movimento para inclinar o labirinto, então a frase padrão ganha esse aviso
    "access": {"pt": "Não acessa câmera, microfone, localização, contatos ou fotos. Usa apenas o sensor de movimento do aparelho para saber a inclinação e rolar as bolinhas; essa leitura fica só no jogo e não é guardada nem enviada.",
               "en": "It does not access the camera, microphone, location, contacts or photos. It only uses the device's motion sensor to read the tilt and roll the balls; that reading stays inside the game and is neither stored nor sent.",
               "es": "No accede a la cámara, el micrófono, la ubicación, los contactos ni las fotos. Solo usa el sensor de movimiento del dispositivo para conocer la inclinación y hacer rodar las bolitas; esa lectura se queda en el juego y no se guarda ni se envía."},
    "howto": {"pt": "Escolha um labirinto e incline o celular para rolar as bolinhas pelas aberturas até o copo do centro. Você ganha quando todas estiverem dentro do copo ao mesmo tempo. Nos ajustes, você pode usar como nível a posição em que está segurando o aparelho.",
              "en": "Choose a maze and tilt your phone to roll the balls through the openings into the cup at the center. You win when all of them are inside the cup at the same time. In settings, you can use the way you are holding the device as level.",
              "es": "Elige un laberinto e inclina el móvil para hacer rodar las bolitas por las aberturas hasta la copa del centro. Ganas cuando todas estén dentro de la copa al mismo tiempo. En ajustes, puedes usar como nivel la posición en que sostienes el dispositivo."}}
FILES = {"privacy": {"pt": "privacidade.html", "en": "privacy.html", "es": "privacidad.html"},
         "support": {"pt": "suporte.html", "en": "support.html", "es": "soporte.html"}}
T = {
 "pt": dict(privacy="Política de Privacidade", support="Suporte", updated="Última atualização", summary="Resumo",
    summary_p="O jogo {game}, da {company}, não coleta, não armazena em servidores e não compartilha nenhum dado pessoal.",
    device="O que fica no seu aparelho",
    device_p="O jogo guarda apenas no próprio aparelho {saved}. Essas informações não saem do aparelho e são apagadas quando o jogo é desinstalado.",
    nots="O que o jogo não faz",
    nots_l=["Não pede cadastro, nome, e-mail ou telefone.", "Não usa a internet para funcionar.",
            "Não exibe anúncios e não usa ferramentas de rastreamento ou de análise de uso.",
            "Não acessa câmera, microfone, localização, contatos ou fotos."],
    rank="Ranking e conquistas (opcional)", rank_p="O jogo pode enviar suas pontuações e conquistas ao Game Center, da Apple, ou ao Google Play Games, do Google, se você usar esses serviços no aparelho. São eles que guardam seu apelido, suas pontuações e suas conquistas, de acordo com as políticas de privacidade da Apple e do Google; a {company} não recebe nem armazena esses dados. Quem não usa esses serviços joga normalmente, sem ranking, e pode apagar os dados nas configurações do Game Center ou no perfil do Play Games.",
    kids="Crianças", kids_p="O jogo pode ser usado por pessoas de qualquer idade e não coleta dados de crianças nem de adultos.",
    changes="Mudanças nesta política",
    changes_p="Se uma versão futura passar a tratar algum dado, esta página será atualizada antes da publicação dessa versão.",
    contact="Contato", how="Como jogar", help="Precisa de ajuda?",
    help_p="Para dúvidas, problemas ou sugestões, escreva para {email}. Conte qual é o seu aparelho e o que aconteceu; respondemos o mais rápido possível.",
    sound="Não sai som?", sound_p="Confira o volume do aparelho e o botão de som no canto superior direito do jogo.",
    also="Veja também", games="Jogos da IDVF Tecnologia"),
 "en": dict(privacy="Privacy Policy", support="Support", updated="Last updated", summary="Summary",
    summary_p="The game {game}, by {company}, does not collect, store on servers or share any personal data.",
    device="What stays on your device",
    device_p="The game stores only on your own device {saved}. This information never leaves the device and is erased when the game is uninstalled.",
    nots="What the game does not do",
    nots_l=["It does not ask for sign-up, name, e-mail or phone number.", "It does not need the internet to work.",
            "It shows no ads and uses no tracking or analytics tools.",
            "It does not access the camera, microphone, location, contacts or photos."],
    rank="Leaderboards and achievements (optional)", rank_p="The game can send your scores and achievements to Apple's Game Center or to Google Play Games, if you use those services on your device. They store your nickname, scores and achievements under Apple's and Google's privacy policies; {company} does not receive or store this data. If you do not use those services, the game works normally without leaderboards, and you can delete the data in the Game Center settings or in your Play Games profile.",
    kids="Children", kids_p="The game can be used by people of any age and collects no data from children or adults.",
    changes="Changes to this policy",
    changes_p="If a future version starts handling any data, this page will be updated before that version is released.",
    contact="Contact", how="How to play", help="Need help?",
    help_p="For questions, problems or suggestions, write to {email}. Tell us which device you use and what happened; we reply as soon as we can.",
    sound="No sound?", sound_p="Check the device volume and the sound button in the top right corner of the game.",
    also="See also", games="Games by IDVF Tecnologia"),
 "es": dict(privacy="Política de Privacidad", support="Soporte", updated="Última actualización", summary="Resumen",
    summary_p="El juego {game}, de {company}, no recopila, no almacena en servidores y no comparte ningún dato personal.",
    device="Lo que queda en tu dispositivo",
    device_p="El juego guarda solo en el propio dispositivo {saved}. Esta información no sale del dispositivo y se borra al desinstalar el juego.",
    nots="Lo que el juego no hace",
    nots_l=["No pide registro, nombre, correo ni teléfono.", "No necesita internet para funcionar.",
            "No muestra anuncios ni usa herramientas de rastreo o de análisis de uso.",
            "No accede a la cámara, el micrófono, la ubicación, los contactos ni las fotos."],
    rank="Clasificación y logros (opcional)", rank_p="El juego puede enviar tus puntuaciones y logros a Game Center, de Apple, o a Google Play Games, de Google, si usas esos servicios en tu dispositivo. Son ellos quienes guardan tu apodo, tus puntuaciones y tus logros, según las políticas de privacidad de Apple y de Google; {company} no recibe ni almacena esos datos. Quien no usa esos servicios juega con normalidad, sin clasificación, y puede borrar los datos en los ajustes de Game Center o en el perfil de Play Games.",
    kids="Niños", kids_p="El juego puede ser usado por personas de cualquier edad y no recopila datos de niños ni de adultos.",
    changes="Cambios en esta política",
    changes_p="Si una versión futura empieza a tratar algún dato, esta página se actualizará antes de publicar esa versión.",
    contact="Contacto", how="Cómo jugar", help="¿Necesitas ayuda?",
    help_p="Para dudas, problemas o sugerencias, escribe a {email}. Cuéntanos qué dispositivo usas y qué ocurrió; respondemos lo antes posible.",
    sound="¿No hay sonido?", sound_p="Revisa el volumen del dispositivo y el botón de sonido en la esquina superior derecha del juego.",
    also="Ver también", games="Juegos de IDVF Tecnologia"),
}
LANG_NAMES = {"pt": "Português", "en": "English", "es": "Español"}
HTML_LANG = {"pt": "pt-BR", "en": "en", "es": "es"}

# junta os seis idiomas de idiomas.py; as páginas deles se chamam privacy-<idioma>.html e support-<idioma>.html
LANGS = ["pt", "en", "es"] + list(idiomas.LANG_NAMES)
LANG_NAMES.update(idiomas.LANG_NAMES)
HTML_LANG.update(idiomas.HTML_LANG)
UPDATED.update(idiomas.UPDATED)
T.update(idiomas.T)
# os idiomas de tools/traducoes/<código>.json
import importlib.util
_spec = importlib.util.spec_from_file_location("idiomas_lojas", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "idiomas.py"))
_lojas = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_lojas)   # tools/idiomas.py (tem o mesmo nome do módulo daqui)
traducoes = _lojas.traducoes
RTL = {"ar"}
MORE = traducoes()
for _lang, _tr in MORE.items():
    LANGS.append(_lang)
    LANG_NAMES[_lang] = _tr["lang_name"]
    HTML_LANG[_lang] = {"zht": "zh-Hant"}.get(_lang, _lang)
    UPDATED[_lang] = _tr["site"]["updated"]
    T[_lang] = _tr["site"]["T"]
for _lang in idiomas.LANG_NAMES:
    FILES["privacy"][_lang] = f"privacy-{_lang}.html"
    FILES["support"][_lang] = f"support-{_lang}.html"
    for _slug, _g in idiomas.GAMES.items():
        GAMES[_slug][_lang] = _g["name"][_lang]
        for _field in ("saved", "access", "howto"):
            if _field in _g:
                GAMES[_slug][_field][_lang] = _g[_field][_lang]
for _lang, _tr in MORE.items():
    FILES["privacy"][_lang] = f"privacy-{_lang}.html"
    FILES["support"][_lang] = f"support-{_lang}.html"
    for _slug, _g in _tr["site"]["games"].items():
        GAMES[_slug][_lang] = _tr["store"][_slug]["title"]
        for _field, _text in _g.items():
            GAMES[_slug][_field][_lang] = _text
# Resta Um 3D: nome, o que guarda e como se joga vêm de tools/resta_um/<idioma>.json, nos 21 idiomas
import json as _json
GAMES["resta-um"] = {"saved": {}, "howto": {}}
for _lang in LANGS:
    _r = _json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "tools", "resta_um", _lang + ".json")))
    GAMES["resta-um"][_lang] = _r["store"]["title"]
    GAMES["resta-um"]["saved"][_lang] = _r["site"]["saved"]
    GAMES["resta-um"]["howto"][_lang] = _r["site"]["howto"]
CSS = """body{font-family:system-ui,-apple-system,sans-serif;max-width:42rem;margin:2rem auto;padding:0 1rem;line-height:1.6;color:#222;background:#fff}
h1{font-size:1.6rem}h2{font-size:1.15rem;margin-top:2rem}nav{font-size:.9rem;margin-bottom:1.5rem}a{color:#8a4b12}
@media (prefers-color-scheme:dark){body{color:#eee;background:#16181b}a{color:#e0a060}}"""


def page(lang, title, body, langs_nav):
    return f"""<!doctype html>
<html lang="{HTML_LANG[lang]}"{' dir="rtl"' if lang in RTL else ''}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>{CSS}</style>
</head>
<body>
<nav>{langs_nav}</nav>
{body}
</body>
</html>
"""


def politica(lang):
    """Os trechos sobre anúncios e compras (site/politica/<idioma>.json; validar.py confere)."""
    return json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "politica", lang + ".json")))


def linked(text):
    """Transforma o endereço da política do Google num link."""
    url = "https://policies.google.com/privacy"
    return text.replace(url, f'<a href="{url}">{url}</a>')


def mail(): return f'<a href="mailto:{EMAIL}">{EMAIL}</a>'


def main():
    index = []
    for slug, g in GAMES.items():
        os.makedirs(slug, exist_ok=True)
        for kind in ("privacy", "support"):
            for lang in LANGS:
                t = T[lang]
                name = g[lang]
                nav = " · ".join(f'<a href="{FILES[kind][l]}">{LANG_NAMES[l]}</a>' for l in LANGS)
                if kind == "privacy":
                    p = politica(lang)
                    # a frase antiga "não exibe anúncios" dá lugar à de que a empresa não tem servidores
                    nots = t["nots_l"][:2] + [p["no_servers"].format(company=COMPANY), g["access"][lang] if "access" in g else t["nots_l"][3]]
                    items = "".join(f"<li>{x}</li>" for x in nots)
                    body = (f"<h1>{name} — {t['privacy']}</h1><p>{t['updated']}: {UPDATED[lang]}.</p>"
                            f"<h2>{t['summary']}</h2><p>{p['summary_p'].format(game=name, company=COMPANY)}</p>"
                            f"<h2>{t['device']}</h2><p>{t['device_p'].format(saved=g['saved'][lang])}</p>"
                            f"<h2>{t['nots']}</h2><ul>{items}</ul>"
                            f"<h2>{p['ads']}</h2><p>{linked(p['ads_p'].format(company=COMPANY))}</p>"
                            f"<h2>{p['analytics']}</h2><p>{p['analytics_p'].format(company=COMPANY)}</p>"
                            f"<h2>{p['purchases']}</h2><p>{p['purchases_p'].format(company=COMPANY)}</p>"
                            f"<h2>{t['rank']}</h2><p>{t['rank_p'].format(company=COMPANY)}</p>"
                            f"<h2>{t['kids']}</h2><p>{p['kids_p'].format(company=COMPANY)}</p>"
                            f"<h2>{t['changes']}</h2><p>{t['changes_p']}</p>"
                            f"<h2>{t['contact']}</h2><p>{COMPANY} — {mail()}</p>"
                            f"<h2>{t['also']}</h2><p><a href=\"{FILES['support'][lang]}\">{t['support']}</a></p>")
                else:
                    body = (f"<h1>{name} — {t['support']}</h1>"
                            f"<h2>{t['help']}</h2><p>{t['help_p'].format(email=mail())}</p>"
                            f"<h2>{t['how']}</h2><p>{g['howto'][lang]}</p>"
                            f"<h2>{t['sound']}</h2><p>{t['sound_p']}</p>"
                            f"<h2>{t['also']}</h2><p><a href=\"{FILES['privacy'][lang]}\">{t['privacy']}</a></p>")
                open(os.path.join(slug, FILES[kind][lang]), "w").write(page(lang, f"{name} — {t[kind]}", body, nav))
        links = " · ".join(f'<a href="{slug}/{FILES[k]["pt"]}">{T["pt"][k]}</a>' for k in ("privacy", "support"))
        index.append(f"<h2>{g['pt']} / {g['en']} / {g['es']}</h2><p>{links}</p>")
    open("index.html", "w").write(page("pt", "IDVF Tecnologia — Jogos", f"<h1>{T['pt']['games']}</h1>{''.join(index)}<p>{COMPANY} — {mail()}</p>", ""))


if __name__ == "__main__":
    main()
