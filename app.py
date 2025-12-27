# # =========================
# # Rainfall & Irrigation Analysis - Streamlit App
# # =========================

# import streamlit as st
# import pandas as pd
# import numpy as np

# from sklearn.preprocessing import StandardScaler, OneHotEncoder
# from sklearn.decomposition import PCA
# from sklearn.cluster import KMeans, DBSCAN
# from sklearn.compose import ColumnTransformer
# from sklearn.pipeline import Pipeline
# from sklearn.metrics import silhouette_score, davies_bouldin_score

# import plotly.express as px

# # -------------------------
# # Page config (MUST be first Streamlit command)
# # -------------------------
# st.set_page_config(
#     page_title="Rainfall & Irrigation Analysis",
#     layout="wide"
# )

# # -------------------------
# # Load dataset
# # -------------------------
# @st.cache_data
# def load_data():
#     return pd.read_csv(
#         "rainfall_irrigation_50000.csv",
#         parse_dates=["date"]
#     )

# df = load_data()

# # -------------------------
# # Header
# # -------------------------
# st.title("🌧️ Rainfall & Irrigation Pattern Analysis")
# st.caption("Unsupervised Machine Learning | PCA | K-Means | DBSCAN")

# # -------------------------
# # Dataset Preview
# # -------------------------
# st.header("📊 Dataset Preview")

# col1, col2 = st.columns([3, 1])
# with col1:
#     st.dataframe(df.head(10), use_container_width=True)
# with col2:
#     st.write("**Rows:**", df.shape[0])
#     st.write("**Columns:**", df.shape[1])

# # -------------------------
# # Feature selection
# # -------------------------
# num_features = [
#     "rainfall_mm",
#     "temperature_c",
#     "humidity_percent",
#     "soil_moisture_percent",
#     "irrigation_lph"
# ]

# cat_features = ["crop_type", "region"]

# # -------------------------
# # Preprocessing
# # -------------------------
# numeric_transformer = Pipeline([
#     ("scaler", StandardScaler())
# ])

# categorical_transformer = Pipeline([
#     ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False))
# ])

# preprocessor = ColumnTransformer(
#     transformers=[
#         ("num", numeric_transformer, num_features),
#         ("cat", categorical_transformer, cat_features),
#     ]
# )

# X = df[num_features + cat_features]
# X_prep = preprocessor.fit_transform(X)

# # -------------------------
# # PCA
# # -------------------------
# pca = PCA(n_components=3, random_state=42)
# X_pca = pca.fit_transform(X_prep)

# # -------------------------
# # Trend Analysis
# # -------------------------
# st.header("📈 Rainfall vs Irrigation Trend")

# monthly = (
#     df.set_index("date")
#       .resample("M")[["rainfall_mm", "irrigation_lph"]]
#       .mean()
#       .reset_index()
# )

# fig_trend = px.line(
#     monthly,
#     x="date",
#     y=["rainfall_mm", "irrigation_lph"],
#     labels={"value": "Value", "variable": "Metric"},
#     title="Monthly Average Trend"
# )

# st.plotly_chart(fig_trend, use_container_width=True)

# # -------------------------
# # K-Means Clustering
# # -------------------------
# st.header("🧩 K-Means Clustering")

# k = st.slider("Select number of clusters (K)", 2, 8, 4)

# kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
# clusters = kmeans.fit_predict(X_pca)

# df["kmeans_cluster"] = clusters

# # PCA scatter
# pca_df = pd.DataFrame(X_pca, columns=["PCA1", "PCA2", "PCA3"])
# pca_df["cluster"] = clusters

# fig_kmeans = px.scatter(
#     pca_df,
#     x="PCA1",
#     y="PCA2",
#     color="cluster",
#     title="K-Means Clusters in PCA Space",
#     opacity=0.6
# )

# st.plotly_chart(fig_kmeans, use_container_width=True)

# # Cluster summary
# st.subheader("Cluster-wise Feature Summary")

# cluster_summary = (
#     df.groupby("kmeans_cluster")[num_features]
#       .mean()
#       .round(2)
# )

# st.dataframe(cluster_summary, use_container_width=True)

# # -------------------------
# # DBSCAN
# # -------------------------
# st.header("📌 DBSCAN Clustering")

# dbscan = DBSCAN(eps=0.7, min_samples=10)
# db_clusters = dbscan.fit_predict(X_pca)

# pca_df["dbscan_cluster"] = db_clusters

# fig_dbscan = px.scatter(
#     pca_df,
#     x="PCA1",
#     y="PCA2",
#     color="dbscan_cluster",
#     title="DBSCAN Clusters (-1 = Noise)",
#     opacity=0.6
# )

# st.plotly_chart(fig_dbscan, use_container_width=True)

# # -------------------------
# # Evaluation Metrics
# # -------------------------
# st.header("📐 Clustering Evaluation")

# sil = silhouette_score(X_pca, clusters)
# dbi = davies_bouldin_score(X_pca, clusters)

# c1, c2 = st.columns(2)
# c1.metric("Silhouette Score", f"{sil:.3f}")
# c2.metric("Davies–Bouldin Index", f"{dbi:.3f}")

# # -------------------------
# # Footer
# # -------------------------
# st.divider()
# st.caption("Project: Rainfall & Irrigation Analysis for Water Resource Management")






















# =========================
# Rainfall & Irrigation Analysis - Streamlit App
# =========================
import streamlit as st
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans, DBSCAN
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.metrics import silhouette_score, davies_bouldin_score
import plotly.express as px

# -------------------------
# Page config
# -------------------------
st.set_page_config(
    page_title="Rainfall & Irrigation Analysis",
    layout="wide"
)

# -------------------------
# Dataset upload / load
# -------------------------
st.header("📂 Upload Dataset (optional)")
uploaded_file = st.file_uploader("Upload your CSV file (optional)", type=["csv"])

@st.cache_data
def load_default_data():
    df = pd.read_csv("rainfall_irrigation_50000.csv", parse_dates=["date"])
    # Add lat/lon if missing
    if "lat" not in df.columns or "lon" not in df.columns:
        df["lat"] = np.random.uniform(8.0, 37.0, len(df))
        df["lon"] = np.random.uniform(68.0, 97.0, len(df))
    return df

if uploaded_file:
    df = pd.read_csv(uploaded_file, parse_dates=["date"])
    st.success("✅ Dataset uploaded successfully")
else:
    df = load_default_data()
    st.info("Using default dataset")

# -------------------------
# Header
# -------------------------
st.title("🌧️ Rainfall & Irrigation Pattern Analysis")
st.caption("Unsupervised Machine Learning | PCA | K-Means | DBSCAN")

# -------------------------
# Dataset Preview
# -------------------------
st.header("📊 Dataset Preview")
col1, col2 = st.columns([3, 1])
with col1:
    st.dataframe(df.head(10), use_container_width=True)
with col2:
    st.write("**Rows:**", df.shape[0])
    st.write("**Columns:**", df.shape[1])

# -------------------------
# Feature selection
# -------------------------
num_features = [
    "rainfall_mm",
    "temperature_c",
    "humidity_percent",
    "soil_moisture_percent",
    "irrigation_lph"
]

cat_features = ["crop_type", "region"]

# -------------------------
# Preprocessing
# -------------------------
numeric_transformer = Pipeline([
    ("scaler", StandardScaler())
])

categorical_transformer = Pipeline([
    ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False))
])

preprocessor = ColumnTransformer(
    transformers=[
        ("num", numeric_transformer, num_features),
        ("cat", categorical_transformer, cat_features),
    ]
)

X = df[num_features + cat_features]
X_prep = preprocessor.fit_transform(X)

# -------------------------
# PCA
# -------------------------
pca = PCA(n_components=3, random_state=42)
X_pca = pca.fit_transform(X_prep)

# -------------------------
# Trend Analysis
# -------------------------
st.header("📈 Rainfall vs Irrigation Trend")

monthly = (
    df.set_index("date")
      .resample("M")[["rainfall_mm", "irrigation_lph"]]
      .mean()
      .reset_index()
)

fig_trend = px.line(
    monthly,
    x="date",
    y=["rainfall_mm", "irrigation_lph"],
    labels={"value": "Value", "variable": "Metric"},
    title="Monthly Average Trend"
)
st.plotly_chart(fig_trend, use_container_width=True)

# -------------------------
# Geographical Distribution
# -------------------------
st.header("🗺️ Geographical Distribution")
if "lat" in df.columns and "lon" in df.columns:
    metric = st.selectbox("Select metric for map", ["rainfall_mm", "irrigation_lph"])
    fig_map = px.scatter_mapbox(
        df,
        lat="lat",
        lon="lon",
        color=metric,
        size=metric,
        color_continuous_scale="Viridis",
        size_max=15,
        zoom=3,
        mapbox_style="carto-positron",
        hover_data=["crop_type", "region", metric]
    )
    st.plotly_chart(fig_map, use_container_width=True)
else:
    st.warning("Latitude/Longitude data not available in dataset")

# -------------------------
# K-Means Clustering
# -------------------------
st.header("🧩 K-Means Clustering")
k = st.slider("Select number of clusters (K)", 2, 8, 4)

kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
clusters = kmeans.fit_predict(X_pca)
df["kmeans_cluster"] = clusters

pca_df = pd.DataFrame(X_pca, columns=["PCA1", "PCA2", "PCA3"])
pca_df["cluster"] = clusters

fig_kmeans = px.scatter(
    pca_df,
    x="PCA1",
    y="PCA2",
    color="cluster",
    title="K-Means Clusters in PCA Space",
    opacity=0.6
)
st.plotly_chart(fig_kmeans, use_container_width=True)

# Cluster summary
st.subheader("Cluster-wise Feature Summary")
cluster_summary = (
    df.groupby("kmeans_cluster")[num_features]
      .mean()
      .round(2)
)
st.dataframe(cluster_summary, use_container_width=True)

# -------------------------
# DBSCAN
# -------------------------
st.header("📌 DBSCAN Clustering")
dbscan = DBSCAN(eps=0.7, min_samples=10)
db_clusters = dbscan.fit_predict(X_pca)
pca_df["dbscan_cluster"] = db_clusters

fig_dbscan = px.scatter(
    pca_df,
    x="PCA1",
    y="PCA2",
    color="dbscan_cluster",
    title="DBSCAN Clusters (-1 = Noise)",
    opacity=0.6
)
st.plotly_chart(fig_dbscan, use_container_width=True)

# -------------------------
# Evaluation Metrics
# -------------------------
st.header("📐 Clustering Evaluation")
sil = silhouette_score(X_pca, clusters)
dbi = davies_bouldin_score(X_pca, clusters)

c1, c2 = st.columns(2)
c1.metric("Silhouette Score", f"{sil:.3f}")
c2.metric("Davies–Bouldin Index", f"{dbi:.3f}")

# -------------------------
# Footer
# -------------------------
st.divider()
st.caption("Project: Rainfall & Irrigation Analysis for Water Resource Management")
