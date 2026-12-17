"""Métricas AARS del Nivel 1 del convertidor de planillas.

Definiciones: notas/ensayo/features/conversor-planillas/metrics.md
Datos: notas/ensayo/datos/{usuarios,eventos,satisfaccion}-real.csv
Uso: python3 2026-12-16-2200-metrics.py [carpeta_datos]
Hora local de todos los países expuestos: UTC-3 (AR, UY y CL en diciembre).
"""
import csv, sys, datetime as dt
from collections import defaultdict, Counter

DIR = sys.argv[1] if len(sys.argv) > 1 else "notas/ensayo/datos"
INTERNAL_DOMAIN = "rutinapp.com.ar"
LOCAL = dt.timedelta(hours=-3)


def ts(s):
    return dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ")


def lday(s):
    return (ts(s) + LOCAL).date()


def D(s):
    return dt.date.fromisoformat(s)


users = {r["user_id"]: r for r in csv.DictReader(open(f"{DIR}/usuarios-real.csv", encoding="utf-8"))}
raw = list(csv.DictReader(open(f"{DIR}/eventos-real.csv", encoding="utf-8")))
sat = list(csv.DictReader(open(f"{DIR}/satisfaccion-real.csv", encoding="utf-8")))

# ---------------------------------------------------------------- limpieza
# 1. duplicados: mismo usuario, evento y propiedades, a 2 s o menos
props = [c for c in raw[0] if c not in ("event_id", "timestamp")]
raw.sort(key=lambda e: e["timestamp"])
last, ev, dups = {}, [], 0
for e in raw:
    k = tuple(e[c] for c in props)
    if k in last and (ts(e["timestamp"]) - last[k]).total_seconds() <= 2:
        dups += 1
        continue
    last[k] = ts(e["timestamp"])
    ev.append(e)
# 2. renombre: aviso_enviado -> aviso_trainer_enviado
first_new = min(e["timestamp"] for e in ev if e["event"] == "aviso_trainer_enviado")
last_old = max(e["timestamp"] for e in ev if e["event"] == "aviso_enviado")
for e in ev:
    if e["event"] == "aviso_trainer_enviado":
        e["event"] = "aviso_enviado"

print("== Limpieza")
print(f"eventos crudos {len(raw)}, duplicados quitados {dups} ({dups/len(raw):.1%}), quedan {len(ev)}")
print(f"aviso_enviado hasta {last_old}; aviso_trainer_enviado desde {first_new} -> unificados")
print("eventos pedidos y ausentes:",
      [x for x in ["planilla_conectada", "alumno_configurado", "rutina_dia_enviada_trainer", "aviso_enviado",
                   "rutina_dia_marcada", "error_reportado", "planilla_cambio_estructura", "tanda_diaria_enviada",
                   "csat_enviado", "csat_respondido"] if x not in {e["event"] for e in ev}])
for c in ["version_planilla", "estado_whatsapp"]:
    n = [e for e in ev if e["event"] == "rutina_dia_enviada_trainer"]
    print(f"rutina_dia_enviada_trainer con {c} vacío: {sum(1 for e in n if not e[c])} de {len(n)}")

# ---------------------------------------------------------------- audiencia
by_user = defaultdict(list)
for e in ev:
    by_user[e["user_id"]].append(e)


def why_out(u):
    r = []
    if u["email"].endswith("@" + INTERNAL_DOMAIN): r.append("email interno")
    if u["rol"] != "trainer": r.append(f"rol {u['rol']}")
    if u["pais"] != "AR": r.append(f"país {u['pais']}")
    if not 10 <= int(u["tamano_cuenta"]) <= 50: r.append(f"{u['tamano_cuenta']} alumnos")
    if u["nivel"] != "nivel_1": r.append(f"nivel {u['nivel']}")
    return r


aud = [uid for uid, u in users.items() if not why_out(u)]
print("\n== Audiencia (trainer, AR, 10 a 50 alumnos, nivel_1, sin email interno)")
for uid, u in users.items():
    w = why_out(u)
    print(f"  {'IN ' if not w else 'out'} {uid} {u['email']:<32} {u['fecha_exposicion']} tam {u['tamano_cuenta']:>3} {', '.join(w)}")

# ---------------------------------------------------------------- por trainer
sends_all = [e for e in ev if e["event"] == "rutina_dia_enviada_trainer"]
level_send_days = sorted({D(e["fecha"]) for e in ev if e["event"] == "tanda_diaria_enviada"})
first2_level = level_send_days[:2]
close = max(lday(e["timestamp"]) for e in ev)
print(f"\nDías con envíos del nivel: {level_send_days[0]} a {level_send_days[-1]}; dos primeros: {first2_level}; cierre de datos: {close}")

R = {}
for uid in aud:
    E = by_user[uid]
    sends = [e for e in E if e["event"] == "rutina_dia_enviada_trainer"]
    tandas = {D(e["fecha"]): e for e in E if e["event"] == "tanda_diaria_enviada"}
    sdays = sorted(d for d, t in tandas.items() if int(t["rutinas_del_dia"]) + int(t["avisos_del_dia"]) > 0)
    first = sdays[0]
    week_end = first + dt.timedelta(days=6)
    wdays = [d for d in sdays if d <= week_end]
    complete = close >= week_end
    delivered = [e for e in sends if e["estado_whatsapp"] in ("delivered", "read")]
    own2 = sdays[:2]
    acq_own = any(D(e["fecha_rutina"]) in own2 for e in delivered)
    acq_level = any(D(e["fecha_rutina"]) in first2_level for e in delivered)
    first_img_level = any(D(e["fecha_rutina"]) in first2_level for e in sends)

    avisos = {(e["alumno_id"], lday(e["timestamp"])) for e in E if e["event"] == "aviso_enviado"}
    marks = {}
    for e in E:
        if e["event"] == "rutina_dia_marcada":
            marks[(e["alumno_id"], D(e["fecha_rutina"]))] = e
    recv = [e for e in sends if D(e["fecha_rutina"]) <= week_end]
    keys = [(e["alumno_id"], D(e["fecha_rutina"])) for e in recv]
    appr = [k for k in keys if k in marks and marks[k]["marca"] == "mandaria_asi" and k not in avisos]
    with_aviso = [k for k in keys if k in avisos]
    unmarked = [k for k in keys if k not in marks]
    err_marked = [k for k in keys if k in marks and marks[k]["marca"] == "tiene_error" and k not in avisos]
    silent = [e for e in E if e["event"] == "error_reportado" and e["tuvo_aviso"] == "no"]
    c1 = len(recv) >= 10 and len(appr) / len(recv) >= 0.8
    c2 = not silent
    act_12 = len(recv) >= 10 and c1 and c2

    mdays_ts = {lday(e["timestamp"]) for e in E if e["event"] == "rutina_dia_marcada"}
    mdays_fr = {D(e["fecha_rutina"]) for e in E if e["event"] == "rutina_dia_marcada"}
    ret_days = [d for d in wdays if d in mdays_ts]
    ret_sig = complete and len(ret_days) / len(wdays) >= 0.8 and any(d in mdays_ts for d in wdays[-2:])
    alt_days = [d for d in wdays if d in mdays_fr]
    ret_alt = complete and len(alt_days) / len(wdays) >= 0.8 and any(d in mdays_fr for d in wdays[-2:])
    lags = sorted((ts(m["timestamp"]) - ts(s["timestamp"])).total_seconds() / 3600
                  for s in recv for m in [marks.get((s["alumno_id"], D(s["fecha_rutina"])))] if m)
    csat = [r for r in sat if r["user_id"] == uid]
    R[uid] = dict(email=users[uid]["email"], tam=users[uid]["tamano_cuenta"], sdays=sdays, wdays=wdays, week_end=week_end,
                  complete=complete, acq_own=acq_own, acq_level=acq_level, cohort=first_img_level,
                  recv=len(recv), appr=len(appr), aviso=len(with_aviso), unmarked=len(unmarked), err_marked=len(err_marked),
                  silent=len(silent), c1=c1, c2=c2, act=act_12, ret_days=len(ret_days), alt_days=len(alt_days),
                  ret=act_12 and ret_sig, ret_sig=ret_sig, ret_alt=act_12 and ret_alt,
                  lag_med=lags[len(lags) // 2] if lags else None, mdays_ts=mdays_ts, first=first,
                  csat_shown=bool(csat), csat=csat[0] if csat else None,
                  estructura=next((e["estructura"] for e in E if e["event"] == "planilla_conectada"), ""),
                  formato=next((e["formato"] for e in E if e["event"] == "planilla_conectada"), ""),
                  plataforma=users[uid]["plataforma"])

print("\n== Por trainer de la audiencia")
for uid, r in R.items():
    print(f"\n{uid} {r['email']} ({r['tam']} alumnos, {r['formato']}, {r['estructura']}, {r['plataforma']})")
    print(f"  días con envíos {r['sdays'][0]}..{r['sdays'][-1]}; semana {r['first']}..{r['week_end']} "
          f"({len(r['wdays'])} días con envíos){'' if r['complete'] else ' INCOMPLETA al cierre'}")
    print(f"  acquisition: propios 2 primeros días {r['acq_own']}, 2 primeros días del nivel {r['acq_level']}")
    print(f"  rutinas recibidas en la semana {r['recv']}: aprobadas {r['appr']} ({r['appr']/r['recv']:.0%}), "
          f"con aviso {r['aviso']}, sin marcar {r['unmarked']}, 'tiene_error' sin aviso {r['err_marked']}")
    print(f"  errores sin aviso (error_reportado tuvo_aviso=no): {r['silent']}; cond1 {r['c1']} cond2 {r['c2']} cond3 no computable")
    print(f"  días con envíos con al menos una marca: por hora de la marca {r['ret_days']}/{len(r['wdays'])}, "
          f"por fecha_rutina {r['alt_days']}/{len(r['wdays'])}; uno de los dos últimos: {r['ret_sig']}")
    print(f"  demora mediana envío -> marca: {r['lag_med']:.1f} h" if r['lag_med'] is not None else "  sin marcas")
    print(f"  csat: {r['csat']['respondida'] + ' ' + r['csat']['puntaje'] if r['csat'] else 'no mostrado'}")

# ---------------------------------------------------------------- métricas
N = len(aud)
coh = [u for u in aud if R[u]["cohort"]]
print(f"\n== Métricas (denominador: {N} trainers de la audiencia; cohorte con primera imagen en {first2_level}: {len(coh)})")
acq_own = sum(R[u]["acq_own"] for u in aud)
acq_lvl = sum(R[u]["acq_level"] for u in aud)
print(f"acquisition, ventana = 2 primeros días con envíos de cada trainer: {acq_own}/{N}")
print(f"acquisition, ventana = 2 primeros días con envíos del nivel:       {acq_lvl}/{N}")
elig = [u for u in aud if R[u]["recv"] >= 10]
act = sum(R[u]["act"] for u in elig)
print(f"activation con condiciones 1 y 2 (3 no computable): {act}/{len(elig)} con >=10 rutinas; en la cohorte: "
      f"{sum(R[u]['act'] for u in coh)}/{len(coh)}")
ret = sum(R[u]["ret"] for u in aud)
print(f"retention (activation 1+2 y marcas por hora de la marca): {ret}/{N}; en la cohorte {sum(R[u]['ret'] for u in coh)}/{len(coh)}")
print(f"retention (misma regla, marcas por fecha_rutina):         {sum(R[u]['ret_alt'] for u in aud)}/{N}")
sat_ok = sum(1 for u in aud if R[u]["csat"] and R[u]["csat"]["puntaje"] in ("4", "5"))
shown = [u for u in aud if R[u]["csat_shown"]]
resp = [u for u in shown if R[u]["csat"]["respondida"] == "sí"]
print(f"satisfaction: {sat_ok}/{N}; mostrado a {len(shown)}, respondieron {len(resp)} "
      f"({len(resp)/len(shown):.0%}); 4 o 5 entre quienes respondieron {sat_ok}/{len(resp)}")
print(f"  todo el instrumento (todos los expuestos): mostrado {len(sat)}, respondido "
      f"{sum(r['respondida']=='sí' for r in sat)}")

print("\n== Embudo (audiencia)")
print(f"expuestos {N} -> imagen entregada {acq_own} -> valor (act. 1+2) {act} -> volvieron (retention) {ret}")

print("\n== Curva de retención: parte de la cohorte que marcó al menos una rutina en el día k de envíos")
for label, key in [("por hora de la marca", "mdays_ts")]:
    for k in range(7):
        row = []
        for u in coh:
            w = R[u]["wdays"]
            if k < len(w):
                row.append(w[k] in R[u][key])
        if row:
            print(f"  día {k+1}: {sum(row)}/{len(row)}")

# ---------------------------------------------------------------- cortes
print("\n== Avisos por motivo, estructura y formato (audiencia, semana)")
mot = defaultdict(Counter)
for uid in aud:
    for e in by_user[uid]:
        if e["event"] == "aviso_enviado" and lday(e["timestamp"]) <= R[uid]["week_end"]:
            mot[(R[uid]["estructura"], R[uid]["formato"])][e["motivo"]] += 1
for k, c in mot.items():
    n_r = sum(R[u]["recv"] for u in aud if (R[u]["estructura"], R[u]["formato"]) == k)
    print(f"  {k}: {sum(c.values())} avisos / {n_r} rutinas enviadas -> {dict(c)}")

print("\n== Avisos por día y version_planilla (por trainer)")
for uid in aud:
    E = by_user[uid]
    per = Counter(lday(e["timestamp"]) for e in E if e["event"] == "aviso_enviado")
    sd = Counter(D(e["fecha_rutina"]) for e in E if e["event"] == "rutina_dia_enviada_trainer")
    vers = sorted({e["version_planilla"] for e in E if e["event"] == "rutina_dia_enviada_trainer" and e["version_planilla"]})
    print(f"  {R[uid]['email']}: " + ", ".join(f"{d.strftime('%a%d')} {per[d]}/{sd[d]}" for d in sorted(sd)))
    print(f"     versiones de planilla vistas: {len(vers)} -> {', '.join(v[5:16] for v in vers)}")

print("\n== error_reportado, todos los expuestos")
for e in ev:
    if e["event"] == "error_reportado" and e["tuvo_aviso"] == "no":
        print(f"  {users[e['user_id']]['email']:<32} {e['fecha_rutina']} campo {e['campo']:<10} por {e['clasificado_por']}")

print("\n== Hora local de las marcas (audiencia)")
for uid in aud:
    h = Counter((ts(e["timestamp"]) + LOCAL).hour for e in by_user[uid] if e["event"] == "rutina_dia_marcada")
    print(f"  {R[uid]['email']:<32} " + " ".join(f"{k}h:{v}" for k, v in sorted(h.items())))

print("\n== Comparación: mismas reglas sobre todos los expuestos con envíos")
for uid, u in users.items():
    s = [e for e in by_user[uid] if e["event"] == "rutina_dia_enviada_trainer"]
    m = [e for e in by_user[uid] if e["event"] == "rutina_dia_marcada"]
    if uid in aud: continue
    print(f"  {u['email']:<32} {', '.join(why_out(u))}: {len(s)} imágenes, {len(m)} marcas, "
          f"{sum(1 for e in by_user[uid] if e['event']=='error_reportado' and e['tuvo_aviso']=='no')} errores sin aviso")
