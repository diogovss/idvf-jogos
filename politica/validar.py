#!/usr/bin/env python3
"""Confere site/politica/<código>.json contra en.json: mesmas chaves, mesmos marcadores {game} e
{company} e o endereço da política do Google intacto. Uso: python3 validar.py [códigos...]"""
import glob, json, os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
en = json.load(open(os.path.join(here, "en.json")))
codes = sys.argv[1:] or sorted(os.path.basename(p)[:-5] for p in glob.glob(os.path.join(here, "*.json")))
bad = 0
for code in codes:
    d = json.load(open(os.path.join(here, code + ".json")))
    for k in en:
        if not str(d.get(k, "")).strip(): print(code, "falta", k); bad += 1
        elif sorted(re.findall(r"\{\w+\}", d[k])) != sorted(re.findall(r"\{\w+\}", en[k])): print(code, "marcadores diferentes em", k); bad += 1
        elif ("https://policies.google.com/privacy" in en[k]) != ("https://policies.google.com/privacy" in d[k]): print(code, "endereço do Google em", k); bad += 1
        elif re.search("[‎‏‪-‮]", d[k]): print(code, "caractere invisível em", k); bad += 1
    for k in d:
        if k not in en: print(code, "chave a mais", k); bad += 1
print("ok" if not bad else f"{bad} problemas", "-", len(codes), "idiomas")
sys.exit(1 if bad else 0)
