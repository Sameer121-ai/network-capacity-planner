import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib
matplotlib.use("Agg")
from capacity_planner import analyze_capacity, get_summary
from report_export import export_to_excel, export_to_pdf

st.set_page_config(page_title="Network Capacity Planner", layout="wide")
st.title("Network Capacity Planner")
st.markdown("**Network Deployment Tools | Mohammad Sameeruddin**")
st.divider()

if "sites" not in st.session_state:
    st.session_state.sites = []

st.header("Add Network Site")
col1, col2, col3 = st.columns(3)
with col1:
    site_name = st.text_input("Site Name", value="Addison-TX-Edge-01")
    region = st.selectbox("Region", ["North America", "South America", "Europe", "Asia Pacific", "Middle East"])
with col2:
    device_type = st.selectbox("Device Type", ["DWDM Terminal", "Edge Router", "Core Switch", "Optical Amplifier", "Metro Switch"])
    total_capacity = st.number_input("Total Capacity (Gbps)", min_value=1.0, max_value=100000.0, value=100.0)
with col3:
    current_traffic = st.number_input("Current Traffic (Gbps)", min_value=0.0, max_value=100000.0, value=75.0)

if st.button("Add Site", type="primary"):
    st.session_state.sites.append({"site_name": site_name, "region": region, "device_type": device_type, "total_capacity_gbps": total_capacity, "current_traffic_gbps": current_traffic})
    st.success(f"Site {site_name} added successfully!")

if st.button("Clear All Sites"):
    st.session_state.sites = []
    st.rerun()

st.divider()

if st.session_state.sites:
    recommendations = analyze_capacity(st.session_state.sites)
    summary = get_summary(recommendations)

    st.header("Capacity Summary")
    col1, col2, col3, col4, col5, col6 = st.columns(6)
    col1.metric("Total Sites", summary["total"])
    col2.metric("Critical", summary["critical"])
    col3.metric("High Priority", summary["high"])
    col4.metric("Medium", summary["medium"])
    col5.metric("Upgrade Now", summary["upgrade_now"])
    col6.metric("Decommission", summary["decommission"])

    st.divider()
    st.header("Capacity Analysis")
    df = pd.DataFrame(recommendations)
    priority_filter = st.selectbox("Filter by Priority", ["All", "Critical", "High", "Medium", "Low"])
    filtered_df = df if priority_filter == "All" else df[df["Priority"] == priority_filter]
    st.dataframe(filtered_df, use_container_width=True)

    st.divider()
    st.header("Utilization Chart")
    fig, ax = plt.subplots(figsize=(10, 5))
    colors_list = []
    for u in filtered_df["Utilization (%)"]:
        if u >= 90:
            colors_list.append("#ff4444")
        elif u >= 75:
            colors_list.append("#ffa500")
        elif u >= 60:
            colors_list.append("#ffdd57")
        elif u <= 20:
            colors_list.append("#87CEEB")
        else:
            colors_list.append("#90EE90")
    ax.barh(filtered_df["Site Name"], filtered_df["Utilization (%)"], color=colors_list)
    ax.axvline(x=90, color="red", linestyle="--", linewidth=1.5, label="Critical (90%)")
    ax.axvline(x=75, color="orange", linestyle="--", linewidth=1.5, label="High (75%)")
    ax.axvline(x=60, color="yellow", linestyle="--", linewidth=1.5, label="Medium (60%)")
    ax.set_xlabel("Utilization (%)")
    ax.set_title("Network Capacity Utilization by Site")
    ax.legend()
    ax.grid(True, alpha=0.3)
    st.pyplot(fig)
    plt.close()

    st.divider()
    st.header("Recommendations")
    for _, row in filtered_df.iterrows():
        with st.expander(f"{row['Site Name']} — {row['Action']} — {row['Priority']}"):
            st.write(f"**Recommendation:** {row['Recommendation']}")
            st.write(f"**Device Type:** {row['Device Type']}")
            st.write(f"**Region:** {row['Region']}")
            st.write(f"**Utilization:** {row['Utilization (%)']}%")

    st.divider()
    st.header("Download Reports")
    col1, col2 = st.columns(2)
    with col1:
        excel_file = export_to_excel(recommendations)
        with open(excel_file, "rb") as f:
            st.download_button(label="Download Excel Report", data=f, file_name="capacity_plan.xlsx", mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
    with col2:
        pdf_file = export_to_pdf(recommendations)
        with open(pdf_file, "rb") as f:
            st.download_button(label="Download PDF Report", data=f, file_name="capacity_plan.pdf", mime="application/pdf")
else:
    st.info("No sites added yet. Add a site above to get started!")
