# armed-occupation-act 
*A Spatial History of the Armed Occupation Act of 1842*

### [Overleaf Draft](https://www.overleaf.com/project/6ac98ed87517ad9581826c9d/share#45c76b703f4153953cf35a6a1c3698a2d680f85e72bdd25f)

### Research Question

#### Among Armed Occupation Act claimants from 1842–1848, why did claims fail?
- **H1a:** Claims on lower-rated land were more likely to fail than claims on higher-rated land.
- **H1b:** Claims in sections with more inundated or wet records were more likely to fail.
- **H1c:** Single men were more likely to fail than heads of families.
- **H1d:** Claims within a given distance of a reported attack or threat were more likely to fail than claims farther away.

### Repository Structure
```
armed-occupation-act/
├── data/                                           # Primary sources and extracted features
│   ├── conflict/                                     # Conflict events dated 1848 or earlier
│   ├── congress-abstract/                            # 1848 Abstract and OCR outputs
│   │   ├── gemini/                                     # Earlier Gemini run
│   │   └── gemini-batch/                               # Gemini batch run
│   │       ├── batches/                                  # Batch jobs
│   │       ├── pages/                                    # Table page images
│   │       └── raw/                                      # One json reply per page
│   ├── labins/                                       # LABINS data
│   │   ├── diagram-batch/                              # Diagram transcription
│   │   │   ├── batches/                                  # Batch jobs
│   │   │   ├── images/                                   # Diagram page images
│   │   │   ├── pages/                                    # Page numbers per township
│   │   │   ├── raw/                                      # One json reply per diagram
│   │   │   ├── sketches/                                 # Diagram sketches
│   │   │   └── tifs/                                     # Diagram scans
│   │   ├── diagram-pilot/                              # CV outputs for pilot diagram pipeline
│   │   ├── fieldnotes/                                 # CV outputs for fieldnotes
│   │   │   ├── batches/                                  # Batch jobs
│   │   │   ├── env/                                      # Environment layer
│   │   │   ├── images/                                   # Field note page images
│   │   │   ├── raw/                                      # One json reply per page
│   │   │   └── tifs/                                     # Field note scans
│   │   ├── index-ocr/                                  # OCR outputs for indexes
│   │   ├── index-ocr-check/                            # OCR heuristic confidence charts
│   │   ├── index-pdfs/                                 # Scraped indexes and diagrams
│   │   ├── index-clean/                                # Validation for linkage failures
│   │   ├── master-spotcheck/                           # Surveyor hand validation
│   │   ├── searchidx-only-check/                       # Silver failed TWP resolution
│   │   └── site/                                       # LABINS sitemap
│   └── plss/                                         # BLM and FGDL PLSS layers
├── results/                                        # Analysis outputs
├── scraper-labins.ipynb                            # Scraper for LABINS indexes and diagrams
├── ocr-congress.ipynb                              # OCR for 1848 Abstract of claims
├── ocr-labins-index.ipynb                          # OCR for LABINS index
├── cv-congress.ipynb                               # CV for validating OCR and builds claimant layer
├── cv-labins-diagram.ipynb                         # CV for LABINS pilot pipeline
├── cv-labins-fieldnote.ipynb                       # CV for LABINS fieldnote transcription
├── env-layer.ipynb                                 # Extracting fieldnote features for layer
├── conflict-layer.ipynb                            # Extracting conflict features for layer
├── analysis.ipynb                                  # Quantitative analysis and hypothesis testing
├── environment.yml                                 # Conda stuff
├── FUTURE.md                                       # Post-course project plans (scratch)
└── README.md                                       # You are here
```