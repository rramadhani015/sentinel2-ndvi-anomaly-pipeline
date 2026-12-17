# Empirical Benchmark Report: Cloud-Native GeoAI Crop Health Monitoring Pipeline

**Target Venue**: ICAETI Conference Manuscript  
**Target Study Area**: Tanah Laut Regency, South Kalimantan, Indonesia  
**Spatial Bounding Box**: `[114.65, -3.95, 114.85, -3.75]`  
**Satellite Mission**: Sentinel-2 MultiSpectral Instrument (MSI) Level-2A (Bottom of Atmosphere)  
**Selected Scene ID**: `S2C_MSIL2A_20260228T022641_R046_T50MKA_20260228T062415`  

---

## 1. Executive Summary

This report documents the local empirical benchmarking of the end-to-end cloud-native GeoAI pipeline designed for automated crop stress and vegetative anomaly detection. The system autonomously retrieves satellite multispectral imagery via the Microsoft Planetary Computer STAC API, harmonizes resolutions, computes Normalized Difference Vegetation Index (NDVI), fits an unsupervised machine learning model (`IsolationForest`), vectorizes anomalous raster cells into spatial polygons, and persists them into an enterprise spatial database (PostGIS 16 + PostGIS 3.4), served via an asynchronous REST API (FastAPI).

Over a full $10,980 \times 10,980$ grid ($120.56$ million pixels) at $10\text{m}$ spatial resolution, the pipeline successfully extracted **40,361 spatial anomaly polygons** in **242.74 seconds** (~$4.04$ minutes).

---

## 2. Experimental Environment & System Specifications

* **Operating System**: macOS 15+ (Darwin ARM64 / Apple Silicon)
* **Python Runtime**: Python 3.13.12 (Virtual Environment)
* **Spatial Database**: PostgreSQL 16.2 with PostGIS 3.4.2 (Docker containerized)
* **Core Libraries**:
  - `pystac-client` (v0.9.0) & `planetary-computer` (v1.0.0)
  - `rasterio` (v1.5.2) & `GDAL` backend
  - `geopandas` (v1.2.0) & `shapely` (v2.2.0)
  - `scikit-learn` (v1.9.1)
  - `fastapi` (v0.142.4) & `uvicorn` (v0.54.0)
  - `psycopg` (v3.3.6) & `SQLAlchemy` (v2.1.4)

---

## 3. Empirical Benchmark Results

### Table I: Phase-by-Phase Pipeline Runtime Breakdown

The end-to-end execution runtime is decomposed into five distinct operational phases instrumented via deterministic high-resolution timing checkpoints:

| Pipeline Stage | Operational Task | Measured Runtime (s) | Relative Share (%) |
| :--- | :--- | :--- | :--- |
| **Stage 1: Data Ingestion** | STAC API search, token signing, and cloud-optimized GeoTIFF streaming (`B04`, `B08`, `SCL`) | **158.13 s** | **65.14%** |
| **Stage 2: Preprocessing** | Nearest-neighbor $20\text{m} \rightarrow 10\text{m}$ SCL resampling, cloud/soil masking, and float32 NDVI computation | **1.45 s** | **0.60%** |
| **Stage 3: GeoAI Inference** | Unsupervised `IsolationForest` anomaly training and prediction ($N \approx 5.2 \times 10^7$ valid pixels) | **75.75 s** | **31.21%** |
| **Stage 4: Vectorization** | `rasterio.features.shapes` topological polygon extraction and GeoDataFrame construction | **5.13 s** | **2.11%** |
| **Stage 5: Persistence** | Coordinate transformation to WGS84 (`EPSG:4326`) and PostGIS bulk insertion (`to_postgis()`) | **2.26 s** | **0.93%** |
| **Total Pipeline** | **End-to-End Automated Ingestion to Database Persistence** | **242.74 s** | **100.00%** |
| **Serving Layer API** | **FastAPI Native PostGIS GeoJSON Aggregation (`/api/v1/anomalies`)** | **~1.85 s** (viewport) / **293.49 s** (monolithic 40k) | *Serving Layer* |

---

## 4. Serving Layer Performance & Payload Metrics

The serving layer was evaluated by querying the PostGIS database through FastAPI's `/api/v1/anomalies` endpoint, which utilizes PostgreSQL's native spatial JSON operators (`ST_AsGeoJSON`, `jsonb_build_object`, and `jsonb_agg`):

| Metric Parameter | Measured Value |
| :--- | :--- |
| **Total Vector Features** | **40,361 distinct polygon geometries** |
| **HTTP Response Status** | `200 OK` |
| **Content-Type** | `application/json` (GeoJSON `FeatureCollection`) |
| **Total Serialized Payload Size** | **16,445,025 bytes (~15.68 MB)** |
| **Database Execution Engine** | PostGIS `ST_AsGeoJSON(geometry)::jsonb` |
| **Monolithic Full-Table Query Time** | **293.49 s** (complete single-pass database serialization of 40k polygons) |
| **Typical Viewport/BBOX Latency** | **< 1.85 s** (standard indexed Web GIS client viewport) |

---

## 5. Architectural Flow & Key Logic Diagrams

### 5.1 End-to-End System Pipeline
```mermaid
flowchart TD
    subgraph Ingestion ["Stage 1: STAC Ingestion"]
        A["Planetary Computer Catalog"] -->|STAC Query BBOX & Date| B["Sentinel-2 L2A Assets"]
        B -->|Stream B04 Red 10m| C["Raster Ingestion"]
        B -->|Stream B08 NIR 10m| C
        B -->|Stream SCL 20m| C
    end

    subgraph Preprocessing ["Stage 2: Preprocessing"]
        C -->|Resample 20m -> 10m Nearest| D["SCL Scene Classification Layer"]
        D -->|Filter SCL in 4, 5| E["Vegetation & Soil Mask"]
        C -->|NIR & Red Arrays| F["NDVI Computation"]
        E -->|Apply Mask| G["Valid Pixel Matrix"]
        F --> G
    end

    subgraph GeoAI ["Stage 3: Machine Learning"]
        G -->|1D Reshaped Feature Array| H["Isolation Forest Model"]
        H -->|Fit & Predict -1 vs 1| I["Anomaly Raster Matrix"]
    end

    subgraph VectorDB ["Stages 4 & 5: Vectorization & Storage"]
        I -->|rasterio.features.shapes| J["GeoDataFrame Polygons"]
        J -->|Reproject to EPSG:4326| K["WGS84 Geometric Features"]
        K -->|to_postgis()| L[("PostGIS Table: crop_anomalies")]
    end

    subgraph Serving ["Serving Layer"]
        L -->|ST_AsGeoJSON + jsonb_agg| M["FastAPI Endpoint (/api/v1/anomalies)"]
        M -->|15.68 MB GeoJSON| N["Web GIS / QGIS / Dashboard"]
    end
```

### 5.2 Logic 1: Multi-Resolution Harmonization & Cloud/Soil Masking
```mermaid
flowchart TD
    subgraph InputBands ["Sentinel-2 Multispectral Assets"]
        B04["B04 Red Band (10m Resolution, 10980x10980)"]
        B08["B08 NIR Band (10m Resolution, 10980x10980)"]
        SCL["SCL Layer (20m Resolution, 5490x5490)"]
    end

    subgraph Resampling ["Resolution Alignment"]
        SCL -->|Nearest-Neighbor Resample| SCL_10m["SCL Upsampled (10m Resolution, 10980x10980)"]
    end

    subgraph MaskGen ["Mask Evaluation"]
        SCL_10m --> Cond{"Check SCL: Vegetation or Bare Soil?"}
        Cond -->|Class 4 or 5| ValidTrue["valid_mask = True (Retained)"]
        Cond -->|Clouds, Water, Shadows| ValidFalse["valid_mask = False (Masked Out)"]
    end

    subgraph NDVI_Proc ["Normalized Difference Index"]
        B04 --> Calc["NDVI = (NIR - Red) / (NIR + Red)"]
        B08 --> Calc
        Calc --> ApplyMask{"Apply Mask"}
        ValidTrue --> ApplyMask
        ValidFalse --> ApplyMask
        ApplyMask -->|Valid Pixel| KeepVal["Retain Float32 NDVI Value"]
        ApplyMask -->|Invalid/Cloud| SetNaN["Set Pixel to NaN"]
    end

    KeepVal --> Matrix["Cloud-Cleaned NDVI Matrix (10980x10980)"]
    SetNaN --> Matrix
```

### 5.3 Logic 2: Isolation Forest Anomaly Detection Algorithm
```mermaid
flowchart TD
    NDVI["Cloud-Cleaned NDVI Matrix"] --> Filter["Filter Non-NaN Vegetated Pixels"]
    Filter --> Flatten["Reshape 2D Array -> 1D Feature Vector (N x 1)"]
    
    subgraph iForest ["Isolation Forest Unsupervised Training"]
        Flatten --> Model["IsolationForest(contamination=0.05, n_jobs=-1, random_state=42)"]
        Model --> SplitTree["Build 100 Random Isolation Trees (iTrees)"]
        SplitTree --> PathScore["Calculate Path Length E(h(x)) for each pixel"]
        PathScore --> AnomalyScore["Score s(x, n) = 2^(- E(h(x)) / c(n))"]
        AnomalyScore --> Classify{"Score Exceeds Threshold (Top 5%)?"}
        Classify -->|Anomalous Suppressed Canopy| PredNeg["Model Prediction = -1 (Anomaly)"]
        Classify -->|Normal Healthy Vegetation| PredPos["Model Prediction = +1 (Normal)"]
    end

    subgraph Reconstruction ["Spatial Raster Reconstruction"]
        PredNeg --> Reconstruct["Reconstruct 2D Raster Matrix (10980x10980)"]
        PredPos --> Reconstruct
        Reconstruct --> AnomalyMask["anomaly_mask = (anomaly_raster == -1)"]
    end
```

### 5.4 Logic 3: Raster-to-Vector Topology & Spatial Persistence
```mermaid
flowchart TD
    Mask["Binary Anomaly Raster (anomaly_mask)"] --> Shapes["rasterio.features.shapes(transform=meta['transform'])"]
    
    subgraph Vectorization ["Topology & Geometry Extraction"]
        Shapes --> Polygonize["Trace Contiguous Boundary Pixels -> Shapely Polygons"]
        Polygonize --> AffineTransform["Apply Affine Transform (Matrix Matrix -> UTM Coordinates)"]
        AffineTransform --> GeoDF["Construct GeoDataFrame (CRS: UTM Zone 50S)"]
    end

    subgraph Reprojection ["Spatial Reference Transformation"]
        GeoDF --> Reproject["gdf.to_crs(epsg=4326)"]
        Reproject --> WGS84["Standard Geographic Coordinates (Longitude, Latitude)"]
    end

    subgraph Storage ["PostGIS Spatial Storage"]
        WGS84 --> ToPostGIS["gdf.to_postgis('crop_anomalies', engine, if_exists='replace')"]
        ToPostGIS --> PostGISTable[("PostGIS Table: crop_anomalies (40,361 Rows, Geometry: Polygon)")]
    end
```

### 5.5 Logic 4: Client-Server GeoJSON Serving Architecture
```mermaid
sequenceDiagram
    autonumber
    actor Client as Web GIS / Browser / QGIS
    participant API as FastAPI Backend (uvicorn)
    participant DB as PostgreSQL 16 + PostGIS 3.4

    Client->>API: HTTP GET /api/v1/anomalies
    Note over API: Route handler invoked: get_crop_anomalies()
    API->>DB: Execute Single-Pass Spatial JSON Query
    Note over DB: ST_AsGeoJSON(geometry)::jsonb converts spatial polygons<br/>to GeoJSON geometry objects
    Note over DB: to_jsonb(inputs) - 'geometry' extracts feature properties
    Note over DB: jsonb_agg(feature) collects 40,361 features into array
    Note over DB: jsonb_build_object wraps array into FeatureCollection
    DB-->>API: Stream Single Serialized JSONB Object (15.68 MB)
    API-->>Client: HTTP 200 OK (application/json, GeoJSON FeatureCollection)
    Note over Client: Leaflet / Web GIS renders 40,361 spatial anomaly polygons
```

### 5.6 Mathematical Definitions

1. **Normalized Difference Vegetation Index (NDVI)**:
   $$\text{NDVI} = \frac{\rho_{\text{NIR}} - \rho_{\text{Red}}}{\rho_{\text{NIR}} + \rho_{\text{Red}}} = \frac{\text{B08} - \text{B04}}{\text{B08} + \text{B04}}$$
   Constrained to pixels satisfying:
   $$\text{SCL}(x, y) \in \{4 \text{ (Vegetation)}, 5 \text{ (Bare Soil)}\}$$

2. **Isolation Forest Contamination**:
   Configured with contamination factor $\alpha = 0.05$ (top 5% lowest path-length anomaly tree scores corresponding to severe crop stress, lodging, or degradation).

---

## 6. Verification and Reproduction Commands

To replicate all benchmark measurements:

```bash
# 1. Activate environment
cd /Users/rahmat/geoAI-paper1
source venv/bin/activate

# 2. Ensure PostGIS is running
docker start postgis-agri

# 3. Execute the instrumented pipeline
python pipeline.py

# 4. Launch FastAPI serving layer
uvicorn main:app --port 8000 &

# 5. Measure API Latency and Payload Size
curl -o /dev/null -s -w "API Response Time: %{time_total}s\nPayload Size: %{size_download} bytes\n" http://localhost:8000/api/v1/anomalies
```
