"""Warna seri grafik. Dipilih mid-tone agar kontras >= 3:1 terhadap latar putih
dan latar gelap #0b1220, sehingga tidak perlu tahu tema aktif (tema berganti
di sisi browser tanpa rerun Python)."""

ACCENT = "#3b82f6"
RADAR_FILL = "rgba(59, 130, 246, 0.22)"
GRID = "rgba(128, 128, 128, 0.28)"
FALLBACK_TEXT = "#7b8494"

FUNNEL = ["#e5484d", "#dc5f0e", "#6d72f0", "#3b82f6", "#0284c7", "#0e9467"]
PIE = ["#e5484d", "#dc5f0e", "#c4660b", "#3b82f6", "#6d72f0", "#6b7a90"]
BRANDS = {
    "Salad MOI": "#0e9467",
    "EatFit": "#3b82f6",
    "Hola Jus": "#0284c7",
    "Kopi Buah": "#6b7a90",
}


def plotly_layout(**overrides) -> dict:
    layout = dict(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=FALLBACK_TEXT),
    )
    layout.update(overrides)
    return layout
