
from pathlib import Path
import pandas as pd
import streamlit as st
from engine import plan

st.set_page_config(
    page_title="OpsFlow AI | Operations",
    page_icon="📦",
    layout="wide"
)

st.title("OpsFlow AI")
st.caption("OPERATIONS CONTROL TOWER / Inventory & Procurement")

st.info(
    "Demonstration using simulated FMCG data. "
    "Recommendations are not live purchase orders."
)

# Inventory controls

with st.sidebar:
    st.header("Inventory Controls")
    source = st.file_uploader("Upload inventory CSV", type="csv")
    st.caption("Default: bundled demonstration dataset")

# Data loading and validation

try:
    raw = pd.read_csv(
        source if source is not None
        else Path(__file__).parent / "data/inventory.csv"
    )

    required = [
        "sku", "material", "unit", "stock",
        "daily_usage", "lead_days", "safety_stock",
        "pack_size", "supplier"
    ]

    if (
        raw.empty
        or not set(required).issubset(raw.columns)
        or raw[required].isna().any().any()
    ):
        raise ValueError(
            "Inventory is empty or required fields are missing."
        )

    if raw.sku.duplicated().any():
        raise ValueError("SKU values must be unique.")

    if "incoming" not in raw:
        raw["incoming"] = 0

    raw["incoming"] = raw["incoming"].fillna(0)

    df = pd.DataFrame(plan(raw.to_dict("records")))

    for col in ["stock", "daily_usage", "lead_days"]:
        df[col] = pd.to_numeric(df[col])

except (ValueError, KeyError, TypeError, OverflowError) as exc:
    st.error(str(exc))
    st.stop()

# Operational metrics

df["coverage_days"] = df.stock.div(
    df.daily_usage.where(df.daily_usage > 0)
)

df["priority"] = "Normal"

df.loc[
    df.status.eq("REORDER"),
    "priority"
] = "Replenish"

df.loc[
    df.status.eq("REORDER")
    & df.coverage_days.le(df.lead_days),
    "priority"
] = "Urgent"

# Dashboard filters

with st.sidebar:
    suppliers = st.multiselect(
        "Suppliers",
        sorted(df.supplier.unique())
    )

    materials = st.multiselect(
        "Materials",
        sorted(df.material.unique())
    )

    status = st.selectbox(
        "Status",
        ["All", "REORDER", "OK"]
    )

view = df.copy()

if suppliers:
    view = view[view.supplier.isin(suppliers)]

if materials:
    view = view[view.material.isin(materials)]

if status != "All":
    view = view[view.status.eq(status)]

orders = view[view.reorder_qty.gt(0)].copy()

# Executive KPI cards

a, b, c, d = st.columns(4)

a.metric(
    "Materials",
    len(view),
    border=True
)

b.metric(
    "Reorder Candidates",
    len(orders),
    border=True
)

c.metric(
    "Urgent Replenishment",
    int(view.priority.eq("Urgent").sum()),
    border=True
)

d.metric(
    "Suppliers",
    view.supplier.nunique(),
    border=True
)

st.caption("Metrics reflect the selected filters.")

if view.empty:
    st.warning("No materials match the filters.")
    st.stop()

# Dashboard navigation

overview, procurement = st.tabs([
    "Inventory Overview",
    "Procurement Queue"
])

# Inventory overview

with overview:

    st.subheader("Stock Coverage vs Supplier Lead Time")

    chart = view.set_index("sku")[
        ["coverage_days", "lead_days"]
    ].rename(columns={
        "coverage_days": "On-hand Coverage",
        "lead_days": "Supplier Lead Time"
    })

    st.bar_chart(
        chart,
        stack=False,
        y_label="Days"
    )

    st.caption(
        "Coverage excludes incoming stock. "
        "Zero daily usage has undefined coverage. "
        "SKU labels distinguish materials."
    )

    st.subheader("Inventory Register")

    cols = [
        "sku",
        "material",
        "supplier",
        "unit",
        "stock",
        "incoming",
        "position",
        "reorder_point",
        "coverage_days",
        "status",
        "priority"
    ]

    def status_color(value):
        colors = {
            "REORDER": "color: #dc2626; font-weight: bold",
            "OK": "color: #16a34a; font-weight: bold",
            "Urgent": "color: #dc2626; font-weight: bold",
            "Replenish": "color: #d97706; font-weight: bold"
        }

        return colors.get(value, "")

    st.dataframe(
        view[cols]
        .style
        .map(
            status_color,
            subset=["status", "priority"]
        )
        .format(
            {"coverage_days": "{:.1f}"},
            na_rep="—"
        ),
        hide_index=True,
        use_container_width=True
    )

# Procurement recommendations

with procurement:

    st.subheader("Recommended Purchase Quantities")

    st.caption(
        "Reorder point = daily usage × lead time + safety stock. "
        "Order quantities target lead time plus seven days "
        "of demand, rounded to supplier pack size."
    )

    if orders.empty:
        st.success(
            "No replenishment required for this selection."
        )

    else:
        orders["sort_priority"] = orders.priority.map({
            "Urgent": 0,
            "Replenish": 1
        })

        orders = orders.sort_values([
            "sort_priority",
            "supplier",
            "sku"
        ]).drop(columns="sort_priority")

        st.dataframe(
            orders[[
                "sku",
                "material",
                "supplier",
                "priority",
                "reorder_qty",
                "unit",
                "lead_days"
            ]],
            hide_index=True,
            use_container_width=True
        )

    st.download_button(
        "Export Reorder Proposals",
        orders.to_csv(index=False),
        "reorder_proposals.csv",
        "text/csv",
        disabled=orders.empty
    )

    st.warning(
        "Review supplier availability, expiry constraints "
        "and purchase approval before ordering."
    )