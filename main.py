from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, Response
from fastapi.staticfiles import StaticFiles
from sqlalchemy import create_engine, text
import json
import os

app = FastAPI(
    title="Cloud-Native GeoAI Crop Health API",
    description="Serves detected spatial anomalies in crop health via GeoJSON."
)

DB_URL = "postgresql://agri_user:agri_pass@localhost:5432/agri_spatial"
engine = create_engine(DB_URL)

# Mount local static files (for local Leaflet JS & CSS)
static_dir = os.path.join(os.path.dirname(__file__), "static")
if os.path.exists(static_dir):
    app.mount("/static", StaticFiles(directory=static_dir), name="static")

@app.get("/")
def read_root():
    return {"status": "active", "service": "GeoAI Crop Health Pipeline"}

@app.get("/favicon.ico", include_in_schema=False)
def favicon():
    svg_favicon = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><text y=".9em" font-size="90">🌾</text></svg>"""
    return Response(content=svg_favicon, media_type="image/svg+xml")

@app.get("/dashboard")
def get_dashboard():
    """Serves the interactive presentation dashboard over HTTP to avoid file:// origin restrictions."""
    html_path = os.path.join(os.path.dirname(__file__), "presentation_dashboard.html")
    if not os.path.exists(html_path):
        raise HTTPException(status_code=404, detail="presentation_dashboard.html not found.")
    return FileResponse(html_path)

@app.get("/api/v1/anomalies")
def get_crop_anomalies(
    min_lon: float = 114.65,
    min_lat: float = -3.95,
    max_lon: float = 114.85,
    max_lat: float = -3.75,
    limit: int = 5000,
    full_scene: bool = False
):
    """Queries PostGIS with spatial bounding box filter and converts to standard GeoJSON."""
    if full_scene:
        query = text("""
            SELECT jsonb_build_object(
                'type',     'FeatureCollection',
                'features', coalesce(jsonb_agg(features.feature), '[]'::jsonb)
            )
            FROM (
              SELECT jsonb_build_object(
                'type',       'Feature',
                'geometry',   ST_AsGeoJSON(geometry)::jsonb,
                'properties', to_jsonb(inputs) - 'geometry'
              ) AS feature
              FROM crop_anomalies AS inputs
            ) features;
        """)
        params = {}
    else:
        query = text("""
            SELECT jsonb_build_object(
                'type',     'FeatureCollection',
                'features', coalesce(jsonb_agg(features.feature), '[]'::jsonb)
            )
            FROM (
              SELECT jsonb_build_object(
                'type',       'Feature',
                'geometry',   ST_AsGeoJSON(geometry)::jsonb,
                'properties', jsonb_build_object(
                    'id', ctid::text,
                    'anomaly', anomaly,
                    'area_sqm', round(ST_Area(geography(geometry))::numeric, 2)
                )
              ) AS feature
              FROM (
                SELECT ctid, anomaly, geometry
                FROM crop_anomalies
                WHERE ST_Intersects(geometry, ST_MakeEnvelope(:min_lon, :min_lat, :max_lon, :max_lat, 4326))
                ORDER BY ST_Area(geometry) DESC
                LIMIT :limit
              ) AS inputs
            ) features;
        """)
        params = {
            "min_lon": min_lon,
            "min_lat": min_lat,
            "max_lon": max_lon,
            "max_lat": max_lat,
            "limit": limit
        }
    
    try:
        with engine.connect() as conn:
            result = conn.execute(query, params).fetchone()
            geojson_data = result[0]
            return geojson_data
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Database query error: {str(e)}")
