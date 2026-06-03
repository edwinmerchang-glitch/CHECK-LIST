import streamlit as st
import pandas as pd
from datetime import datetime, date
import json
import io

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Checklist Madrugón",
    page_icon="🏪",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── CSS ───────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
/* ---------- global ---------- */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0f172a 0%, #1e293b 100%);
}
[data-testid="stSidebar"] * { color: #e2e8f0 !important; }
[data-testid="stSidebar"] .stSelectbox label,
[data-testid="stSidebar"] .stDateInput label,
[data-testid="stSidebar"] .stTextInput label { color: #94a3b8 !important; font-size: 0.78rem; }

/* Main background */
.main { background: #f8fafc; }

/* Header card */
.header-card {
    background: linear-gradient(135deg, #0f172a 0%, #1e40af 100%);
    border-radius: 16px;
    padding: 28px 36px;
    margin-bottom: 24px;
    color: white;
    box-shadow: 0 4px 24px rgba(15,23,42,0.25);
}
.header-card h1 { font-size: 1.9rem; font-weight: 700; margin: 0 0 4px; letter-spacing: -0.5px; }
.header-card p  { font-size: 0.95rem; opacity: 0.75; margin: 0; }
.header-badge {
    display: inline-block;
    background: rgba(255,255,255,0.15);
    border: 1px solid rgba(255,255,255,0.25);
    border-radius: 20px;
    padding: 4px 14px;
    font-size: 0.78rem;
    font-weight: 600;
    letter-spacing: 0.5px;
    margin-bottom: 12px;
}

/* Section header */
.section-header {
    background: white;
    border-radius: 10px;
    padding: 12px 20px;
    margin: 18px 0 8px;
    font-weight: 700;
    font-size: 0.85rem;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    color: #475569;
    border-left: 4px solid #3b82f6;
    box-shadow: 0 1px 4px rgba(0,0,0,0.06);
}

/* Item card */
.item-card {
    background: white;
    border-radius: 10px;
    padding: 14px 18px;
    margin-bottom: 8px;
    box-shadow: 0 1px 3px rgba(0,0,0,0.07);
    transition: box-shadow 0.2s;
}
.item-card:hover { box-shadow: 0 3px 10px rgba(0,0,0,0.12); }
.item-critical { border-left: 3px solid #ef4444; }
.item-normal   { border-left: 3px solid #e2e8f0; }
.item-label { font-size: 0.88rem; font-weight: 500; color: #1e293b; margin-bottom: 6px; }
.item-critical .item-label::before { content: "⚑ "; color: #ef4444; }
.badge-cumple   { background:#dcfce7; color:#166534; padding:3px 10px; border-radius:20px; font-size:0.78rem; font-weight:600; }
.badge-pendiente{ background:#fef9c3; color:#854d0e; padding:3px 10px; border-radius:20px; font-size:0.78rem; font-weight:600; }
.badge-nocumple { background:#fee2e2; color:#991b1b; padding:3px 10px; border-radius:20px; font-size:0.78rem; font-weight:600; }

/* Metric cards */
.metric-grid { display: flex; gap: 14px; margin-bottom: 22px; flex-wrap: wrap; }
.metric-card {
    flex: 1; min-width: 130px;
    background: white;
    border-radius: 12px;
    padding: 16px 20px;
    box-shadow: 0 1px 4px rgba(0,0,0,0.08);
    text-align: center;
}
.metric-card .metric-num { font-size: 2rem; font-weight: 700; line-height: 1; }
.metric-card .metric-lbl { font-size: 0.72rem; color: #94a3b8; font-weight: 500; margin-top: 4px; text-transform: uppercase; letter-spacing: 0.5px; }
.metric-green .metric-num { color: #16a34a; }
.metric-yellow .metric-num { color: #d97706; }
.metric-red .metric-num   { color: #dc2626; }
.metric-blue .metric-num  { color: #2563eb; }

/* Progress bar */
.prog-wrap { background: #f1f5f9; border-radius: 8px; height: 10px; overflow: hidden; margin: 8px 0 4px; }
.prog-fill  { height: 100%; border-radius: 8px; transition: width 0.5s; }

/* Submit button */
div[data-testid="stButton"] > button {
    background: linear-gradient(135deg, #1e40af, #3b82f6) !important;
    color: white !important;
    border: none !important;
    border-radius: 10px !important;
    padding: 12px 32px !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    width: 100%;
    box-shadow: 0 4px 14px rgba(59,130,246,0.4) !important;
    transition: all 0.2s !important;
}
div[data-testid="stButton"] > button:hover {
    transform: translateY(-1px);
    box-shadow: 0 6px 20px rgba(59,130,246,0.5) !important;
}

/* Info boxes */
.info-box {
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    border-radius: 10px;
    padding: 14px 18px;
    font-size: 0.85rem;
    color: #1e40af;
    margin: 12px 0;
}

/* Tabs */
.stTabs [data-baseweb="tab-list"] { gap: 8px; }
.stTabs [data-baseweb="tab"] {
    border-radius: 8px 8px 0 0 !important;
    font-weight: 500 !important;
    font-size: 0.88rem !important;
}

/* Selectbox in item */
.stSelectbox > div > div { border-radius: 8px !important; border-color: #e2e8f0 !important; }
</style>
""", unsafe_allow_html=True)

# ── Data definitions ──────────────────────────────────────────────────────────
TIENDAS = ["Américas", "Hayuelos", "Salitre", "HSB", "Galerías", "Calle 116", "Cedritos"]

APERTURA_ITEMS = {
    "🎨 MERCADEO": [
        ("Material POP colocado en punto de venta según planograma", False),
        ("Marcación de descuentos en piso de venta visible y correcta", False),
        ("Exhibiciones de combos instaladas según instrucción Compras", False),
        ("Publicidad exterior e interior instalada", False),
        ("Logísticos de material POP entregados y firmados", False),
        ("Fotos de exhibiciones enviadas al director de zona", False),
    ],
    "🛒 COMPRAS": [
        ("Combos y promociones confirmados con Compras", False),
        ("Transferencias de mercancía en estatus 'Recibido' en sistema", False),
        ("Inventario de productos en promoción cuadrado", False),
        ("Precios cargados correctamente en sistema vs. combo físico", True),
        ("Stock suficiente confirmado para duración del evento", True),
    ],
    "⚙️ OPERACIONES": [
        ("Tienda limpia y organizada antes de hora de apertura", False),
        ("Centro comercial da apertura a la hora programada", True),
        ("Personal completo en puesto — asistencia y uniformes", False),
        ("Caja registradora probada con efectivo para cambio", False),
        ("Franjas horarias del evento comunicadas al equipo", False),
    ],
    "📦 BODEGA": [
        ("Programación de entrega de mercancía confirmada", False),
        ("Estatus de transferencias verificado en sistema", False),
        ("Espacio de bodega dispuesto para recibo de mercancía", False),
        ("Personal de bodega informado de horarios de descargue", False),
    ],
    "💻 SISTEMAS": [
        ("Descuentos pasados correctamente en CNP / Fénix", True),
        ("Pantallas de precio actualizadas con descuentos del evento", False),
        ("Fénix funcionando — prueba de transacción realizada", True),
        ("Conexión de Picking activa y funcional", True),
        ("Rappi abierto con menú actualizado", False),
        ("Facturación de preventa cargada en CNP", False),
        ("Consulta de producto disponible sin errores", False),
        ("Revisión de pedidos pendientes antes de abrir", False),
    ],
}

CIERRE_ITEMS = {
    "🎨 MERCADEO": [
        ("Material POP desmontado y almacenado", False),
        ("Foto del desmonte enviada a director de zona", False),
        ("Marcación de descuentos retirada del piso de venta", False),
        ("Exhibiciones de combos desarmadas y mercancía reubicada", False),
    ],
    "🛒 COMPRAS": [
        ("Inventario final de productos en promoción registrado", False),
        ("Diferencias de inventario reportadas a Bodega y Compras", True),
        ("Logísticos de devolución de material firmados", False),
    ],
    "⚙️ OPERACIONES": [
        ("Cierre de caja cuadrado y soportes archivados", True),
        ("Informe de venta del evento enviado a gerente de zona", True),
        ("Novedades del personal reportadas en bitácora", False),
        ("Tienda asegurada — puertas, alarma y luces verificadas", False),
    ],
    "📦 BODEGA": [
        ("Mercancía sobrante devuelta o almacenada correctamente", False),
        ("Estatus de transferencias actualizado al cierre", False),
        ("Bodega limpia y organizada", False),
    ],
    "💻 SISTEMAS": [
        ("Descuentos del evento reversados en CNP / Fénix", True),
        ("Pantallas de precio devueltas a precio regular", False),
        ("Rappi cerrado o actualizado con menú regular", False),
        ("Facturación de preventa verificada — sin pendientes", False),
        ("Conexión Picking cerrada correctamente", False),
        ("Revisión final de pedidos despachados y pendientes", False),
    ],
}

STATUS_OPTIONS = ["— Sin diligenciar —", "✔ Cumple", "⚠ Pendiente", "✖ No Cumple"]
STATUS_EMOJI = {
    "✔ Cumple": "✔ Cumple",
    "⚠ Pendiente": "⚠ Pendiente",
    "✖ No Cumple": "✖ No Cumple",
    "— Sin diligenciar —": "—",
}


# ── Helpers ───────────────────────────────────────────────────────────────────
def init_state(key, items_dict):
    """Initialize session state for a checklist block."""
    for section, items in items_dict.items():
        for i, (label, _) in enumerate(items):
            sk = f"{key}_{section}_{i}_status"
            rk = f"{key}_{section}_{i}_resp"
            ok = f"{key}_{section}_{i}_obs"
            if sk not in st.session_state:
                st.session_state[sk] = "— Sin diligenciar —"
            if rk not in st.session_state:
                st.session_state[rk] = ""
            if ok not in st.session_state:
                st.session_state[ok] = ""


def count_stats(key, items_dict):
    cumple = pendiente = no_cumple = sin = 0
    for section, items in items_dict.items():
        for i in range(len(items)):
            s = st.session_state.get(f"{key}_{section}_{i}_status", "— Sin diligenciar —")
            if s == "✔ Cumple":
                cumple += 1
            elif s == "⚠ Pendiente":
                pendiente += 1
            elif s == "✖ No Cumple":
                no_cumple += 1
            else:
                sin += 1
    total = cumple + pendiente + no_cumple + sin
    return cumple, pendiente, no_cumple, sin, total


def progress_bar(pct, color):
    return f"""
    <div class="prog-wrap">
      <div class="prog-fill" style="width:{pct:.0f}%;background:{color};"></div>
    </div>
    <div style="font-size:0.72rem;color:#94a3b8;text-align:right;">{pct:.0f}% completado</div>
    """


def render_metrics(cumple, pendiente, no_cumple, sin, total):
    pct = (cumple / total * 100) if total else 0
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown(f"""<div class="metric-card metric-green">
            <div class="metric-num">{cumple}</div>
            <div class="metric-lbl">✔ Cumple</div></div>""", unsafe_allow_html=True)
    with col2:
        st.markdown(f"""<div class="metric-card metric-yellow">
            <div class="metric-num">{pendiente}</div>
            <div class="metric-lbl">⚠ Pendiente</div></div>""", unsafe_allow_html=True)
    with col3:
        st.markdown(f"""<div class="metric-card metric-red">
            <div class="metric-num">{no_cumple}</div>
            <div class="metric-lbl">✖ No Cumple</div></div>""", unsafe_allow_html=True)
    with col4:
        st.markdown(f"""<div class="metric-card metric-blue">
            <div class="metric-num">{sin}</div>
            <div class="metric-lbl">Sin diligenciar</div></div>""", unsafe_allow_html=True)
    color = "#16a34a" if pct >= 80 else "#d97706" if pct >= 50 else "#dc2626"
    st.markdown(progress_bar(pct, color), unsafe_allow_html=True)


def render_checklist(key, items_dict):
    init_state(key, items_dict)
    for section, items in items_dict.items():
        st.markdown(f'<div class="section-header">{section}</div>', unsafe_allow_html=True)
        for i, (label, is_critical) in enumerate(items):
            sk = f"{key}_{section}_{i}_status"
            rk = f"{key}_{section}_{i}_resp"
            ok = f"{key}_{section}_{i}_obs"
            card_cls = "item-card item-critical" if is_critical else "item-card item-normal"
            crit_tag = '<span style="color:#ef4444;font-size:0.75rem;font-weight:700;">⚑ CRÍTICO</span> ' if is_critical else ""
            st.markdown(f'<div class="{card_cls}"><div class="item-label">{crit_tag}{label}</div></div>', unsafe_allow_html=True)
            c1, c2, c3 = st.columns([2, 2, 3])
            with c1:
                st.selectbox("Estado", STATUS_OPTIONS,
                             index=STATUS_OPTIONS.index(st.session_state[sk]),
                             key=sk, label_visibility="collapsed")
            with c2:
                st.text_input("Responsable", value=st.session_state[rk],
                              key=rk, placeholder="Responsable…",
                              label_visibility="collapsed")
            with c3:
                st.text_input("Observaciones", value=st.session_state[ok],
                              key=ok, placeholder="Observaciones…",
                              label_visibility="collapsed")
            st.markdown("<hr style='margin:4px 0;border-color:#f1f5f9;'>", unsafe_allow_html=True)


def export_data(info, key, items_dict, tipo):
    rows = []
    for section, items in items_dict.items():
        for i, (label, is_critical) in enumerate(items):
            rows.append({
                "Tienda": info.get("tienda", ""),
                "Tipo": tipo,
                "Sección": section,
                "Ítem": label,
                "Crítico": "Sí" if is_critical else "No",
                "Estado": st.session_state.get(f"{key}_{section}_{i}_status", ""),
                "Responsable": st.session_state.get(f"{key}_{section}_{i}_resp", ""),
                "Observaciones": st.session_state.get(f"{key}_{section}_{i}_obs", ""),
                "Fecha": info.get("fecha", ""),
                "Director": info.get("director", ""),
                "Ciudad": info.get("ciudad", ""),
                "Hora": info.get("hora", ""),
                "Responsable Checklist": info.get("responsable", ""),
            })
    return pd.DataFrame(rows)


# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center;padding:16px 0 24px;">
        <div style="font-size:2.5rem;">🏪</div>
        <div style="font-size:1.1rem;font-weight:700;color:#e2e8f0;">Checklist Madrugón</div>
        <div style="font-size:0.75rem;color:#64748b;margin-top:4px;">Gerente de Zona</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 📋 Información del evento")
    tienda = st.selectbox("Tienda", TIENDAS)
    tipo_checklist = st.radio("Tipo de checklist", ["🌅 Apertura", "🌙 Cierre"],
                               horizontal=True)
    st.markdown("---")
    ciudad = st.text_input("Ciudad / Centro Comercial", placeholder="Ej: Bogotá - Américas")
    fecha = st.date_input("Fecha del evento", value=date.today())
    responsable = st.text_input("Responsable del checklist", placeholder="Nombre completo")
    director = st.text_input("Director de Zona", placeholder="Nombre del director")
    hora = st.time_input("Hora de diligenciamiento", value=datetime.now().time())

    st.markdown("---")
    st.markdown('<div style="font-size:0.75rem;color:#64748b;text-align:center;">Versión 2.0 · 2026</div>',
                unsafe_allow_html=True)

# ── Main ──────────────────────────────────────────────────────────────────────
is_apertura = "Apertura" in tipo_checklist
tipo_str = "APERTURA" if is_apertura else "CIERRE"
items_dict = APERTURA_ITEMS if is_apertura else CIERRE_ITEMS
key_prefix = f"{tienda}_{tipo_str}"

info = {
    "tienda": tienda,
    "ciudad": ciudad,
    "fecha": fecha.strftime("%d/%m/%Y"),
    "responsable": responsable,
    "director": director,
    "hora": hora.strftime("%H:%M"),
}

# Header
icon = "🌅" if is_apertura else "🌙"
color_badge = "#1d4ed8" if is_apertura else "#4f46e5"
st.markdown(f"""
<div class="header-card">
    <div class="header-badge">{icon} {tipo_str}</div>
    <h1>Checklist Madrugón — {tienda}</h1>
    <p>{'Verificación de apertura de tienda antes del evento' if is_apertura else 'Verificación de cierre y desmonte del evento'} · {fecha.strftime("%d de %B de %Y")}</p>
</div>
""", unsafe_allow_html=True)

# Info bar
col_i1, col_i2, col_i3 = st.columns(3)
with col_i1:
    st.markdown(f'<div class="info-box">👤 <b>Responsable:</b> {responsable or "—"}</div>', unsafe_allow_html=True)
with col_i2:
    st.markdown(f'<div class="info-box">🗺️ <b>Director:</b> {director or "—"}</div>', unsafe_allow_html=True)
with col_i3:
    st.markdown(f'<div class="info-box">🕐 <b>Hora:</b> {hora.strftime("%H:%M")} · {ciudad or "—"}</div>', unsafe_allow_html=True)

# Tabs
tab1, tab2 = st.tabs(["📝 Diligenciar Checklist", "📊 Resumen y Exportar"])

with tab1:
    cumple, pendiente, no_cumple, sin, total = count_stats(key_prefix, items_dict)
    render_metrics(cumple, pendiente, no_cumple, sin, total)

    with st.expander("ℹ️ Guía rápida", expanded=False):
        st.markdown("""
        **Estados disponibles:**
        - **✔ Cumple** — El ítem está completamente verificado y en orden.
        - **⚠ Pendiente** — El ítem requiere acción o seguimiento posterior.
        - **✖ No Cumple** — El ítem presenta una novedad crítica.

        **⚑ Ítems críticos** (borde rojo) deben resolverse obligatoriamente antes de continuar.
        """)

    render_checklist(key_prefix, items_dict)

    st.markdown("---")
    st.markdown("### 📝 Observaciones generales")
    obs_gen = st.text_area("", placeholder="Registre aquí novedades generales, situaciones especiales o comentarios para el Director de Zona…",
                            height=120, key=f"{key_prefix}_obs_general")

with tab2:
    cumple, pendiente, no_cumple, sin, total = count_stats(key_prefix, items_dict)
    completados = total - sin
    pct = (cumple / total * 100) if total else 0

    st.markdown("### 📊 Resumen del checklist")
    render_metrics(cumple, pendiente, no_cumple, sin, total)

    # Status summary
    col_s1, col_s2 = st.columns(2)
    with col_s1:
        st.markdown("**Progreso general**")
        color = "#16a34a" if pct >= 80 else "#d97706" if pct >= 50 else "#dc2626"
        msg = "✅ Excelente" if pct == 100 else "🟡 En progreso" if pct >= 50 else "🔴 Requiere atención"
        st.markdown(f"""
        <div style="background:white;border-radius:12px;padding:20px;box-shadow:0 1px 4px rgba(0,0,0,0.08);">
            <div style="font-size:2.5rem;font-weight:700;color:{color};">{pct:.0f}%</div>
            <div style="font-size:0.85rem;color:#475569;">{completados} de {total} ítems diligenciados · {msg}</div>
        </div>
        """, unsafe_allow_html=True)

    with col_s2:
        # Critical items not ok
        critical_issues = []
        for section, items in items_dict.items():
            for i, (label, is_crit) in enumerate(items):
                if is_crit:
                    s = st.session_state.get(f"{key_prefix}_{section}_{i}_status", "— Sin diligenciar —")
                    if s != "✔ Cumple":
                        critical_issues.append((label, s))
        if critical_issues:
            st.markdown(f"**⚑ Ítems críticos sin resolver ({len(critical_issues)})**")
            for lbl, status in critical_issues:
                badge = "badge-pendiente" if "Pendiente" in status else "badge-nocumple" if "No Cumple" in status else ""
                st.markdown(f'<div style="background:#fff7ed;border-left:3px solid #f97316;border-radius:6px;padding:8px 12px;margin:4px 0;font-size:0.83rem;"><b>{lbl}</b><br><span class="{badge}">{status}</span></div>', unsafe_allow_html=True)
        else:
            st.markdown("""<div style="background:#f0fdf4;border-left:3px solid #16a34a;border-radius:6px;padding:16px;font-size:0.85rem;color:#166534;">
                ✅ Todos los ítems críticos están en orden.</div>""", unsafe_allow_html=True)

    # Per-section summary
    st.markdown("---")
    st.markdown("### 📂 Resumen por sección")
    for section, items in items_dict.items():
        s_cumple = sum(1 for i in range(len(items)) if st.session_state.get(f"{key_prefix}_{section}_{i}_status") == "✔ Cumple")
        s_total = len(items)
        s_pct = (s_cumple / s_total * 100) if s_total else 0
        bar_color = "#16a34a" if s_pct == 100 else "#d97706" if s_pct >= 50 else "#dc2626"
        c1, c2 = st.columns([3, 1])
        with c1:
            st.markdown(f"**{section}**")
            st.markdown(f'<div class="prog-wrap"><div class="prog-fill" style="width:{s_pct:.0f}%;background:{bar_color};"></div></div>', unsafe_allow_html=True)
        with c2:
            st.markdown(f'<div style="text-align:right;font-size:0.85rem;color:#475569;padding-top:6px;">{s_cumple}/{s_total}</div>', unsafe_allow_html=True)

    # Export
    st.markdown("---")
    st.markdown("### 📤 Exportar resultados")
    df_export = export_data(info, key_prefix, items_dict, tipo_str)

    col_e1, col_e2 = st.columns(2)
    with col_e1:
        buf = io.BytesIO()
        with pd.ExcelWriter(buf, engine="openpyxl") as writer:
            df_export.to_excel(writer, index=False, sheet_name="Checklist")
        st.download_button(
            label="⬇️ Descargar Excel",
            data=buf.getvalue(),
            file_name=f"checklist_{tienda.replace(' ', '_')}_{tipo_str}_{fecha.strftime('%Y%m%d')}.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
        )
    with col_e2:
        csv_str = df_export.to_csv(index=False).encode("utf-8")
        st.download_button(
            label="⬇️ Descargar CSV",
            data=csv_str,
            file_name=f"checklist_{tienda.replace(' ', '_')}_{tipo_str}_{fecha.strftime('%Y%m%d')}.csv",
            mime="text/csv",
        )
