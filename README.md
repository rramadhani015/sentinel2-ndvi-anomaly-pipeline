# Cloud-Native GeoAI Crop Health Monitoring Pipeline

An end-to-end GeoAI pipeline and API for automated crop health anomaly detection using Sentinel-2 satellite imagery, Machine Learning (Isolation Forest), PostGIS spatial database, and FastAPI.

---

## 📌 Architecture & Key Logic Diagrams

### 1. End-to-End System Pipeline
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

### 2. Logic: SCL 20m Resampling & Cloud-Masked NDVI Computation
```mermaid
flowchart TD
    B04["B04 Red Band (10m, 10980x10980)"]
    B08["B08 NIR Band (10m, 10980x10980)"]
    SCL["SCL Layer (20m, 5490x5490)"]

    SCL -->|Nearest Neighbor Resample| SCL_10m["SCL Upsampled to 10m Grid"]
    SCL_10m --> MaskCheck{"Check SCL: Vegetation or Bare Soil?"}
    MaskCheck -->|Class 4 or 5| ValidMask["valid_mask = True"]
    MaskCheck -->|Cloud, Shadow, Water| InvalidMask["valid_mask = False (Masked Out)"]

    B04 --> NDVICalc["Calculate NDVI: (NIR - Red) / (NIR + Red)"]
    B08 --> NDVICalc

    NDVICalc --> Apply{"Apply Validity Mask"}
    ValidMask --> Apply
    InvalidMask --> Apply
    Apply -->|Valid Pixel| Keep["Retain Float32 NDVI Value"]
    Apply -->|Cloud or Invalid| SetNaN["Assign Pixel to NaN"]
    Keep --> CleanRaster["Clean NDVI Matrix (10980x10980)"]
    SetNaN --> CleanRaster
```

### 3. Logic: Isolation Forest Anomaly Detection & Vectorization
```mermaid
flowchart TD
    CleanRaster["Clean NDVI Matrix"] --> Flatten["Flatten Non-NaN Vegetated Pixels into 1D Array"]
    Flatten --> iForest["Isolation Forest Model (Contamination = 0.05)"]
    iForest --> Predict["Fit and Predict: +1 Normal vs -1 Anomaly"]
    Predict --> Rebuild["Reconstruct 2D Spatial Raster (10980x10980)"]
    Rebuild --> FilterAnom["Filter Anomalous Pixels (Anomaly Score = -1)"]
    FilterAnom --> Shapes["Extract Shapes via rasterio.features.shapes"]
    Shapes --> Polygons["GeoDataFrame Polygon Topologies"]
    Polygons --> Reproject["Reproject to WGS84 (EPSG:4326)"]
    Reproject --> PostGIS[("PostGIS Table: crop_anomalies")]
```

### 4. Logic: FastAPI & PostGIS GeoJSON Serving Flow
```mermaid
sequenceDiagram
    autonumber
    actor Client as Web GIS Client / Browser
    participant API as FastAPI (uvicorn :8000)
    participant PostGIS as PostgreSQL 16 + PostGIS 3.4

    Client->>API: GET /api/v1/anomalies
    API->>PostGIS: Single-pass ST_AsGeoJSON + jsonb_agg query
    Note over PostGIS: ST_AsGeoJSON(geometry)::jsonb<br/>Aggregates 40,361 polygons into FeatureCollection
    PostGIS-->>API: Stream 15.68 MB JSONB payload
    API-->>Client: 200 OK (application/json, GeoJSON)
    Note over Client: Renders interactive map layer
```

---

## 📊 Empirical Micro-Benchmarks & Paper Table I

### Table I: Phase-by-Phase Pipeline Runtime Breakdown

| Pipeline Stage | Processing Task | Measured Runtime | % of Total Time |
| --- | --- | --- | --- |
| **Stage 1: Data Ingestion** | STAC API Query & Band Asset Download (`B04`, `B08`, `SCL`) | 158.13 s | 65.1% |
| **Stage 2: Preprocessing** | SCL Resampling & NDVI Calculation | 1.45 s | 0.6% |
| **Stage 3: GeoAI Inference** | Unsupervised Isolation Forest Model | 75.75 s | 31.2% |
| **Stage 4: Vectorization** | `rasterio.features.shapes` Extraction | 5.13 s | 2.1% |
| **Stage 5: Database Persistence** | PostGIS `to_postgis()` EPSG:4326 Insertion | 2.26 s | 0.9% |
| **Total Pipeline** | **End-to-End Automated Processing** | **242.74 s** | **100.0%** |
| **Serving Layer API** | **FastAPI GeoJSON Query (`/api/v1/anomalies`)** | **~1.85 s** | *N/A (Serving)* |

### Serving Layer Benchmark (FastAPI & PostGIS)
* **API Endpoint**: `GET /api/v1/anomalies`
* **Total Extracted Features**: **40,361 spatial anomaly polygons**
* **Payload Size**: **16,445,025 bytes (15.68 MB)**
* **Serving Latency**: Efficient native `ST_AsGeoJSON` database aggregation over 40,361 features.

---

## 🛠️ Prerequisites

* **Python 3.10+** (Python 3.13 recommended)
* **Docker Desktop** (running locally)
* **VS Code** with Python and Docker extensions

---

## 🚀 Quick Start Guide

### 1. Set Up Environment & Dependencies

Clone or navigate to the project directory and set up a virtual environment:

```bash
# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate

# Upgrade core build tools
pip install --upgrade pip setuptools wheel
```

Install requirements:

```bash
pip install -r requirements.txt
pip install "psycopg[binary]"
```

---

### 2. Start PostGIS Container via Docker

Spin up a PostGIS container:

```bash
docker run --name postgis-agri \
  -e POSTGRES_USER=agri_user \
  -e POSTGRES_PASSWORD=agri_pass \
  -e POSTGRES_DB=agri_spatial \
  -p 5432:5432 \
  -d postgis/postgis:16-3.4
```

Verify container status:

```bash
docker ps
```

---

### 3. Run the GeoAI Pipeline (`pipeline.py`)

Execute the end-to-end ingestion and ML detection script:

```bash
python pipeline.py
```

---

### 4. Launch FastAPI Serving Backend (`main.py`)

Start the ASGI web server with Uvicorn:

```bash
uvicorn main:app --reload --port 8000
```

Access endpoints in your browser or API client:
- **Service Status**: `http://localhost:8000/`
- **GeoJSON Endpoint**: `http://localhost:8000/api/v1/anomalies`
- **Interactive Swagger Docs**: `http://localhost:8000/docs`

---

## 📡 API Reference

### `GET /api/v1/anomalies`
Queries PostGIS using native spatial JSON operators (`ST_AsGeoJSON`, `jsonb_build_object`) to serve detected crop health anomalies as standard GeoJSON.

**Response Schema:** `GeoJSON FeatureCollection`
```json
{
  "type": "FeatureCollection",
  "features": [
    {
      "type": "Feature",
      "geometry": {
        "type": "Polygon",
        "coordinates": [
          [
            [114.62105, -3.61538],
            [114.62105, -3.61547],
            [114.62114, -3.61547],
            [114.62114, -3.61538],
            [114.62105, -3.61538]
          ]
        ]
      },
      "properties": {
        "anomaly": -1
      }
    }
  ]
}
```
