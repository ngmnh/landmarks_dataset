
### landmarks dataset
based on the [Google Landmarks Dataset v2](https://github.com/cvdfoundation/google-landmark)

## Columns
(name (wikidata id)) 

- human_made:
    - instance of (P31)
    - country (missing)
    - located in the administrative territorial entity (P131) 
    - named after (P138)
    - inception (P571)
    - height (P2048)
    - (street address (P6375))
    - (architectural style (P149))


- natural:
    - instance of (P31)
    - country (missing)
    - located in the administrative territorial entity (P131) 
    - elevation above sea level (P2044) 
    - area (P2046) 
    - inception (P571)
    - (mountain range)
    - (named after)

The columns are based on Wikidata and Wikipedia is used to find differences/similarities

A lot of entries are empty

### Possible Wikipedia equiavalents
Wikipedia information is taken from the infoboxes(tables) which have templates, however categories like "style" can have different meaning depending on the template

- instance of:
    - type
    - building type (infobox building)
    - infobox template name
- height / elevation above sea level
    - elevation, elevation_m, elevation_ft
    - height
    - spire height (infobox church building)
- inception 
    - built (infobox military installation)
    - established (infobx museum)
    - opened (infobox venue)
    - completion_date (infobox building)
- country, located in the administrative territorail entity, location
    - location
    - location_town
    - location_country
- named after
    - dedication (infobox church building)
- area
    - area
    - basin_size
    - catchment

## Data
- german_landmarks.csv
    - includes all columns of natural and human_made german landmarks
- german_landmarks_human_made.csv
    - includes all columns of human_made landmarks
- german_landmarks_natural_made.csv
- missing_human_natural_supercategories.csv
    - supercategories which do not have a natural_or_human_made value

## Statistics
- German subset landmarks (wikidata/wikipedia): 19317/3349
    - human_made: 9111
    - natural: 3307
    - missing 


Possible amount of categories (possible, might not be usefull)
| Category    | Wikidata_human_made | Wikidata_natural | Wikipedia_human_made| Wikidata_natural_made|
|---|---|---|---|---|
| country   | ...   |  ...  | ... | ... |
| instance_of     | 9108   | 3433   | 485 | 142 |
| located     | 8835    | 3152   | 956 | 828 |
| inception    | 2897   | 955   | 615 | 50 |
| ... | ... | ... | ... | ... | 

- not much wikipedia information
- German Wikipedia has less Infoboxes than English Wikipedia for German landmarks

### Top 20 wikipedia infotables properties
![Alt text](./img/wikipedia_properties.png)

### Top 20 wikidata properties
![Alt text](./img/wikidata_properties.png)


### Miscellaneous
- Columns can have natural and human_made landmarks, e.g. human_made landmarks can have "elevation above sea level". This can be merge with height. 
- Wikipedia infotable are not consistent
