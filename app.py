import streamlit as st
import pandas as pd
from datetime import datetime
from risk_engine import calculate_risk

# ================== PAGE CONFIG ==================
st.set_page_config(
    page_title="OSINT Vendor Risk Dashboard",
    page_icon="🔍",
    layout="centered"
)

# ================== HEADER ==================
st.title("🔍 OSINT Vendor Risk Dashboard")
st.markdown(
    """
    Tool audit risiko vendor berbasis **Open-Source Intelligence (OSINT)**  
    Digunakan untuk menilai risiko keamanan dasar vendor digital.
    """
)

# ================== INPUT ==================
domain = st.text_input(
    "Masukkan domain vendor",
    placeholder="contoh: kampus.ac.id"
)

# ================== ACTION ==================
if st.button("🔎 Scan Vendor"):
    if domain.strip() == "":
        st.warning("⚠️ Domain tidak boleh kosong")
    else:
        with st.spinner("Melakukan audit OSINT..."):
            result = calculate_risk(domain.strip())

        # ================== SAVE RESULT ==================
        result["scan_time"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        df = pd.DataFrame([result])

        # ================== RESULT ==================
        st.success("✅ Scan selesai")

        # ================== METRICS ==================
        col1, col2 = st.columns(2)
        col1.metric("Risk Level", result.get("risk_level", "N/A"))
        col2.metric("Risk Score", result.get("risk_score", 0))

        # ================== PROGRESS ==================
        st.subheader("Risk Indicator")
        st.progress(min(result.get("risk_score", 0), 100))

        # ================== SECURITY FINDINGS ==================
        st.subheader("Security Findings")
        missing_headers = result.get("missing_security_headers", [])

        if missing_headers:
            st.error("❌ Missing Security Headers")
            st.write(missing_headers)
        else:
            st.success("✅ Semua security header utama tersedia")

        # ================== TABLE ==================
        st.subheader("Audit Result Table")
        st.dataframe(df)

        # ================== CHART ==================
        st.subheader("Risk Score Visualization")
        chart_df = pd.DataFrame({
            "Metric": ["Risk Score"],
            "Value": [result.get("risk_score", 0)]
        })
        st.bar_chart(chart_df.set_index("Metric"))

        # ================== EXPORT CSV ==================
        st.subheader("Export Audit Result")
        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="⬇️ Download Audit Result (CSV)",
            data=csv,
            file_name=f"audit_{result['domain']}.csv",
            mime="text/csv"
        )

        # ================== INTERPRETATION ==================
        st.subheader("Audit Interpretation")
        level = result.get("risk_level", "N/A")

        if level == "LOW":
            st.success("Risiko vendor rendah. Kontrol keamanan dasar sudah memadai.")
        elif level == "MEDIUM":
            st.warning("Risiko vendor sedang. Disarankan evaluasi lanjutan.")
        else:
            st.error("Risiko vendor tinggi. Vendor perlu audit mendalam sebelum kerja sama.")

        # ================== RAW DATA ==================
        with st.expander("🔎 Lihat Detail Teknis (Raw Data)"):
            st.json(result)
