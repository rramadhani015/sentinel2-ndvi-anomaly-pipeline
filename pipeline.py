import time
import numpy as np
import rasterio
from rasterio.enums import Resampling
from rasterio.features import shapes
import geopandas as gpd
from shapely.geometry import shape
from sklearn.ensemble import IsolationForest
from sqlalchemy import create_engine
import pystac_client
import planetary_computer

# 1. Database Connection String
DB_URL = "postgresql://agri_user:agri_pass@localhost:5432/agri_spatial"
engine = create_engine(DB_URL)

# 2. Tanah Laut Bounding Box [min_lon, min_lat, max_lon, max_lat]
BBOX = [114.65, -3.95, 114.85, -3.75] 

def run_pipeline():
    total_start = time.time()
    
    # -------------------------------------------------------------
    # Stage 1: Data Ingestion (STAC API Query & Band Asset Loading)
    # -------------------------------------------------------------
    print("--- Stage 1: STAC API Query & Band Asset Ingestion ---")
    t1_start = time.time()
    
    catalog = pystac_client.Client.open(
        "https://planetarycomputer.microsoft.com/api/stac/v1",
        modifier=planetary_computer.sign_inplace,
    )
    
    search = catalog.search(
        collections=["sentinel-2-l2a"],
        bbox=BBOX,
        datetime="2026-01-01/2026-03-31",
        query={"eo:cloud_cover": {"lt": 60}}
    )
    
    items = list(search.item_collection())
    if not items:
        search = catalog.search(
            collections=["sentinel-2-l2a"],
            bbox=BBOX,
            datetime="2025-01-01/2026-03-31",
        )
        items = list(search.item_collection())
        
    items = sorted(items, key=lambda x: x.properties.get("eo:cloud_cover", 100))
    if not items:
        print("No scenes found matching criteria.")
        return

    item = items[0]
    print(f"Selected Scene: {item.id} (Cloud Cover: {item.properties.get('eo:cloud_cover'):.2f}%)")
    
    red_href = item.assets["B04"].href
    nir_href = item.assets["B08"].href
    scl_href = item.assets["SCL"].href

    with rasterio.open(red_href) as red_src, \
         rasterio.open(nir_href) as nir_src, \
         rasterio.open(scl_href) as scl_src:
        
        red = red_src.read(1).astype('float32')
        nir = nir_src.read(1).astype('float32')
        scl = scl_src.read(
            1,
            out_shape=(red_src.height, red_src.width),
            resampling=Resampling.nearest
        )
        meta = red_src.meta.copy()
        
    t1_time = time.time() - t1_start
    print(f"-> Stage 1 Completed in {t1_time:.2f} s")

    # -------------------------------------------------------------
    # Stage 2: Preprocessing (Cloud Masking & NDVI Computation)
    # -------------------------------------------------------------
    print("--- Stage 2: Preprocessing (Cloud Masking & NDVI Computation) ---")
    t2_start = time.time()
    
    valid_mask = np.isin(scl, [4, 5])  # 4=Vegetation, 5=Bare Soils
    
    np.seterr(divide='ignore', invalid='ignore')
    ndvi = (nir - red) / (nir + red)
    ndvi[~valid_mask] = np.nan

    t2_time = time.time() - t2_start
    print(f"-> Stage 2 Completed in {t2_time:.2f} s")

    # -------------------------------------------------------------
    # Stage 3: GeoAI Inference (Isolation Forest Anomaly Detection)
    # -------------------------------------------------------------
    print("--- Stage 3: GeoAI Inference (Isolation Forest) ---")
    t3_start = time.time()
    
    valid_pixels_idx = ~np.isnan(ndvi)
    ndvi_flat = ndvi[valid_pixels_idx].reshape(-1, 1)

    model = IsolationForest(contamination=0.05, random_state=42, n_jobs=-1)
    preds = model.fit_predict(ndvi_flat)

    anomaly_raster = np.zeros(ndvi.shape, dtype=np.int16)
    anomaly_raster[valid_pixels_idx] = preds
    
    anomaly_mask = (anomaly_raster == -1)

    t3_time = time.time() - t3_start
    print(f"-> Stage 3 Completed in {t3_time:.2f} s")

    # -------------------------------------------------------------
    # Stage 4: Vectorization (Raster-to-Vector Polygon Extraction)
    # -------------------------------------------------------------
    print("--- Stage 4: Vectorization (Feature Polygon Extraction) ---")
    t4_start = time.time()
    
    results = (
        {'properties': {'anomaly': int(v)}, 'geometry': s}
        for i, (s, v) in enumerate(shapes(anomaly_raster, mask=anomaly_mask, transform=meta['transform']))
    )

    geoms = list(results)
    if not geoms:
        print("No anomalies detected.")
        return

    gdf = gpd.GeoDataFrame.from_features(geoms, crs=meta['crs'])

    t4_time = time.time() - t4_start
    print(f"-> Stage 4 Completed in {t4_time:.2f} s (Extracted {len(gdf)} features)")

    # -------------------------------------------------------------
    # Stage 5: Database Persistence (PostGIS Spatial Table Load)
    # -------------------------------------------------------------
    print("--- Stage 5: Database Persistence (PostGIS Insertion) ---")
    t5_start = time.time()
    
    gdf = gdf.to_crs(epsg=4326)
    gdf.to_postgis("crop_anomalies", engine, if_exists="replace", index=False)

    t5_time = time.time() - t5_start
    print(f"-> Stage 5 Completed in {t5_time:.2f} s")

    # -------------------------------------------------------------
    # Overall Performance Summary Table
    # -------------------------------------------------------------
    total_time = time.time() - total_start
    print("\n" + "="*70)
    print("              GEOAI PIPELINE BENCHMARK BREAKDOWN")
    print("="*70)
    print(f"{'Pipeline Stage':<30} | {'Runtime (s)':<12} | {'Share (%)':<10}")
    print("-" * 70)
    print(f"{'Stage 1: Data Ingestion':<30} | {t1_time:>10.2f} s | {t1_time/total_time*100:>8.1f}%")
    print(f"{'Stage 2: Preprocessing & NDVI':<30} | {t2_time:>10.2f} s | {t2_time/total_time*100:>8.1f}%")
    print(f"{'Stage 3: Isolation Forest Inference':<30} | {t3_time:>10.2f} s | {t3_time/total_time*100:>8.1f}%")
    print(f"{'Stage 4: Polygon Vectorization':<30} | {t4_time:>10.2f} s | {t4_time/total_time*100:>8.1f}%")
    print(f"{'Stage 5: PostGIS Load':<30} | {t5_time:>10.2f} s | {t5_time/total_time*100:>8.1f}%")
    print("-" * 70)
    print(f"{'Total End-to-End Pipeline':<30} | {total_time:>10.2f} s | {100.0:>8.1f}%")
    print("="*70 + "\n")

if __name__ == "__main__":
    run_pipeline()
