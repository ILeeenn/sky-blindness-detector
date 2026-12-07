# 🌌 Sky Blindness Detector

**Analyze satellite imagery (`TIF`/`TIFF`) to measure light pollution, classify sky darkness, and identify dark-sky spots for crescent sighting and observatories.**

> 🔒 **Note:** This public repository hosts a masked version of the project. Proprietary integrity-scoring formulas, custom Bortle/observation thresholds, and full cosmic UI animations are hidden.

---

## 💡 What It Does
Light pollution hides the night sky and affects wildlife, human sleep rhythms, and astronomical observation. This local Streamlit app helps evaluate any region from a satellite raster file:

1. **Upload Satellite Raster:** Upload a `.tif` or `.tiff` image of any location on Earth.
2. **Analyze Light & Sky Integrity:** Process the raster data to generate a visual heatmap and a **Starry Sky Integrity** score.
3. **Classify & Guide Observation:** Categorize light pollution levels to help spot darker areas suited for **crescent moon sighting** (such as Ramadan crescent observation) or **astronomical observatories**.

---

## 📊 Sample Output
| Metric | Sample Result |
| :--- | :--- |
| **Input File** | `Sentinel-2_L2A_B04_(Raw).tif` |
| **Starry Sky Integrity** | `66.4%` |
| **Sky Classification** | `Class 5: Suburban Sky` |

---

## 🛠️ Built With
`Python` · `Streamlit` · `Rasterio` · `NumPy` · `Matplotlib`
