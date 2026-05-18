import os
import pandas as pd
import geopandas as gpd
from shapely.geometry import Point
import matplotlib.pyplot as plt
import seaborn as sns
import folium
from folium.plugins import HeatMap

# CONFIGURATION
METRO_CSV = 'data/metro_stations.csv'
STUDIO_CSV = 'data/fitness_studios.csv'
OUTPUT_DIR = 'outputs'
os.makedirs(OUTPUT_DIR, exist_ok=True)

def load_data():
    """Load CSVs and return GeoDataFrames with EPSG:4326."""
    metro = pd.read_csv(METRO_CSV)
    studios = pd.read_csv(STUDIO_CSV)
    
    metro['geometry'] = metro.apply(lambda row: Point(row['longitude'], row['latitude']), axis=1)
    studios['geometry'] = studios.apply(lambda row: Point(row['longitude'], row['latitude']), axis=1)
    
    metro_gdf = gpd.GeoDataFrame(metro, geometry='geometry', crs='EPSG:4326')
    studios_gdf = gpd.GeoDataFrame(studios, geometry='geometry', crs='EPSG:4326')
