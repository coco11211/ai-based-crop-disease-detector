# User Guide - Crop Disease Detector

Welcome to the Crop Disease Detector User Guide! This comprehensive guide will help you make the most of the application.

## Table of Contents

1. [Getting Started](#getting-started)
2. [Main Interface](#main-interface)
3. [Detecting Diseases](#detecting-diseases)
4. [Understanding Results](#understanding-results)
5. [Managing History](#managing-history)
6. [Exporting Reports](#exporting-reports)
7. [Tips and Best Practices](#tips-and-best-practices)
8. [FAQ](#faq)

---

## Getting Started

### First Launch

When you first launch the Crop Disease Detector:

1. The application will create necessary folders:
   - `models/` - For AI model storage
   - `database/` - For detection history
   - `logs/` - For application logs
   - `exports/` - For exported reports
   - `temp/` - For temporary files

2. The AI model will be initialized (may take 10-30 seconds on first run)

3. The main window will appear with three tabs:
   - **🔍 Detection** - Main disease detection interface
   - **📊 History** - View past detections
   - **ℹ️ About** - Application information

### System Status

- Check the status bar at the bottom of the window
- It shows current operation status
- Messages appear after actions (e.g., "Model loaded successfully")

---

## Main Interface

### Window Layout

```
┌─────────────────────────────────────────────────────┐
│ 🌾 Crop Disease Detector       Version 1.0.0        │  <- Header
├─────────────────────────────────────────────────────┤
│  🔍 Detection │ 📊 History │ ℹ️ About                │  <- Tabs
├──────────────────────┬──────────────────────────────┤
│                      │                              │
│   Left Panel         │        Right Panel           │  <- Main Area
│   (Image Upload)     │        (Results)             │
│                      │                              │
└──────────────────────┴──────────────────────────────┘
│ Ready                                                │  <- Status Bar
└─────────────────────────────────────────────────────┘
```

### Menu Bar

**File Menu:**
- **Open Image** - Browse for an image file
- **Exit** - Close the application

**View Menu:**
- **History** - Switch to History tab

**Help Menu:**
- **About** - View application information

---

## Detecting Diseases

### Step-by-Step Detection

#### Step 1: Load an Image

You have three options:

**Option A: Drag and Drop**
1. Locate your plant image in File Explorer
2. Drag the image file
3. Drop it on the upload area
4. Image will appear in the preview

**Option B: Click to Browse**
1. Click anywhere on the upload area
2. File browser will open
3. Navigate to your image
4. Select and click "Open"

**Option C: File Menu**
1. Click "File" > "Open Image"
2. Browse and select your image

**Supported Formats:**
- JPG/JPEG (`.jpg`, `.jpeg`)
- PNG (`.png`)
- BMP (`.bmp`)
- TIFF (`.tiff`)

#### Step 2: Run Detection

1. Click the **🔍 Detect Disease** button
2. Wait for analysis (typically 1-5 seconds)
3. Progress message appears in status bar
4. Results appear on the right panel

#### Step 3: Review Results

The results panel shows:

1. **Disease Name**
   - Main detected disease
   - Formatted for readability

2. **Confidence Score**
   - Percentage (0-100%)
   - Visual progress bar
   - Color-coded:
     - Green: ≥80% (High confidence)
     - Orange: 60-79% (Medium confidence)
     - Red: <60% (Low confidence)

3. **Crop Type**
   - Automatically extracted from disease class
   - e.g., "Tomato", "Apple", "Corn"

4. **Severity Level**
   - None (Healthy)
   - Low
   - Low to Moderate
   - Moderate
   - High
   - Critical

5. **Disease Description**
   - What the disease is
   - How it affects the plant

6. **Recommended Treatment**
   - Steps to treat the disease
   - Prevention measures
   - Agricultural practices

7. **Top 5 Predictions**
   - Alternative possibilities
   - Each with confidence score
   - Useful for borderline cases

---

## Understanding Results

### Interpreting Confidence Scores

| Confidence | Interpretation | Action |
|------------|----------------|---------|
| 90-100% | Very High | Trust the result |
| 80-89% | High | Likely accurate |
| 70-79% | Good | Probably correct |
| 60-69% | Moderate | Check top 5 predictions |
| <60% | Low | Consult expert, retake photo |

### Severity Levels Explained

**None (Healthy)**
- Plant shows no disease symptoms
- Continue normal care
- Monitor regularly

**Low / Low to Moderate**
- Early stage or minor infection
- Easy to treat
- Good prognosis with treatment

**Moderate**
- Noticeable disease symptoms
- Requires prompt treatment
- May affect yield if untreated

**High**
- Significant infection
- Urgent treatment needed
- Risk of spread to other plants

**Critical**
- Severe infection (e.g., Late Blight)
- Immediate action required
- May require plant removal
- High risk to entire crop

### When to Trust Results

✅ **Trust the result when:**
- Confidence is >80%
- Image is clear and well-lit
- Disease symptoms are visible
- Top 5 predictions are consistent

⚠️ **Be cautious when:**
- Confidence is <70%
- Image quality is poor
- Top predictions are very different
- Plant symptoms are unclear

❌ **Don't rely solely on the result when:**
- Confidence is <50%
- Dealing with critical decisions
- Expensive treatments required
- Always consult agricultural expert for confirmation

---

## Managing History

### Viewing History

1. Click the **📊 History** tab
2. Table shows all past detections:
   - ID number
   - Date and time
   - Disease detected
   - Confidence percentage
   - Crop type
   - Severity level

### Sorting and Searching

- Click column headers to sort
- Most recent detections appear first
- Use system search to find specific entries

### Viewing Details

1. Double-click any row in the history table
2. Pop-up shows complete detection information
3. Includes all metadata and notes

### Refreshing History

- Click **🔄 Refresh** button
- Reloads history from database
- Useful after making changes

### Clearing History

⚠️ **Warning:** This action cannot be undone!

1. Click **🗑️ Clear All** button
2. Confirmation dialog appears
3. Click "Yes" to confirm
4. All history records will be deleted
5. Database will be reset

---

## Exporting Reports

### Saving Results to History

1. After detection, click **💾 Save Result**
2. Record is added to database
3. Confirmation message appears
4. View in History tab

### Exporting Single Detection to PDF

**Create a professional report:**

1. After detection, click **📄 Export PDF**
2. Choose save location and filename
3. PDF report includes:
   - Application header
   - Report generation date
   - Original image
   - Detection results table
   - Disease description
   - Treatment recommendations
   - Top 5 predictions
   - Footer with credits

**Use cases:**
- Share with agricultural extension officers
- Keep physical records
- Submit to insurance
- Document crop health over time

### Exporting History to CSV

**Export all data for analysis:**

1. Go to **📊 History** tab
2. Click **📊 Export History**
3. Choose save location and filename
4. CSV file includes:
   - ID
   - Date & Time
   - Image Name
   - Disease Detected
   - Confidence (%)
   - Crop Type
   - Severity
   - Notes

**Use cases:**
- Analyze trends in Excel
- Create charts and graphs
- Share data with researchers
- Import into other software
- Long-term record keeping

---

## Tips and Best Practices

### Getting Best Results

#### Image Quality

**✅ DO:**
- Use good lighting (natural light preferred)
- Get close to affected area
- Keep camera steady
- Ensure disease symptoms are visible
- Take multiple angles if unsure
- Use at least 640x640 resolution

**❌ DON'T:**
- Use blurry or out-of-focus images
- Include too much background
- Shoot in very dark conditions
- Use heavily filtered images
- Submit very small images (<200x200)

#### Photo Composition

**Ideal photo should:**
- Focus on diseased leaf or fruit
- Fill most of frame with plant material
- Show clear disease symptoms
- Have minimal background clutter
- Be properly exposed (not too dark/bright)

### When to Take Photos

**Best times:**
- Mid-morning (after dew dries)
- Late afternoon (good natural light)
- On cloudy days (even lighting)

**Avoid:**
- Direct harsh sunlight (causes shadows)
- Very early morning (moisture/dew)
- Night (artificial lighting distorts colors)

### Regular Monitoring

**Create a routine:**
1. Check plants weekly
2. Document with photos
3. Save detections to history
4. Export monthly reports
5. Track disease patterns
6. Identify problem areas

### Data Management

**Keep organized:**
- Save detection PDFs by date
- Export CSV monthly
- Back up database file
- Organize photos in folders
- Name files descriptively

---

## FAQ

### General Questions

**Q: Is internet required?**
A: No, the application works completely offline once installed.

**Q: How accurate is the detection?**
A: The model is trained on thousands of images and achieves good accuracy, but always verify with an expert for critical decisions.

**Q: Can I use photos from the internet?**
A: Yes, but results are best with photos from your own plants.

**Q: Does it work for all crops?**
A: Currently supports 5 crops (Apple, Corn, Grape, Potato, Tomato). More crops planned for future versions.

**Q: Can it detect multiple diseases in one image?**
A: No, it detects the most prominent disease. For multiple issues, take separate photos of each problem area.

### Technical Questions

**Q: Why is the first detection slow?**
A: The AI model loads into memory on first use. Subsequent detections are faster.

**Q: Can I retrain the model?**
A: The current version doesn't support retraining, but the architecture allows it with proper setup.

**Q: Where is data stored?**
A: All data is stored locally in the application folder under `database/`.

**Q: How much disk space is needed?**
A: Approximately 2GB for the application, plus storage for your images and exports.

**Q: Can I run multiple instances?**
A: Yes, but they share the same database. Be careful with concurrent access.

### Usage Questions

**Q: What if confidence is low?**
A: Retake the photo with better lighting/focus, or consult the top 5 predictions for alternatives.

**Q: Can I edit saved detections?**
A: Not in current version. You can delete and re-run detection.

**Q: How many records can history store?**
A: Limited only by disk space. Thousands of records can be stored.

**Q: Can I export just specific date ranges?**
A: Not currently. Export exports all history. Use Excel to filter the CSV.

**Q: What if I delete a detection by mistake?**
A: Deletions are permanent. Keep regular backups of the database file.

---

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| Ctrl+O | Open Image |
| Ctrl+Q | Quit Application |
| Ctrl+Tab | Switch Tabs |
| Delete | Clear current image |
| F5 | Refresh History |

---

## Getting Help

If you need assistance:

1. **Check this guide** for detailed instructions
2. **Review the README.md** for technical details
3. **Check logs** at `logs/app.log` for error details
4. **Submit an issue** on GitHub with:
   - Screenshot of the problem
   - Steps to reproduce
   - Error messages
   - System information

---

## Best Practices Summary

1. ✅ Use clear, well-lit photos
2. ✅ Focus on diseased areas
3. ✅ Check confidence scores
4. ✅ Save important detections
5. ✅ Export regular backups
6. ✅ Verify critical decisions with experts
7. ✅ Keep the application updated
8. ✅ Monitor plants regularly
9. ✅ Document treatment outcomes
10. ✅ Share results with agricultural professionals

---

**Happy Detecting! 🌾**

For more information, visit the [GitHub repository](https://github.com/yourusername/ai-based-crop-disease-detector).
