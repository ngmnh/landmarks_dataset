
### landmarks dataset
based on the [Google Landmarks Dataset v2](https://github.com/cvdfoundation/google-landmark)

The csv-files are here
[link to the csvs:](https://tubcloud.tu-berlin.de/s/bRrDPAtc6PMiKmP)

- wikidata_allProperties: all the wikidata properties and their values
- wikidata_instanceOf: all the wikidata instances of values of the landmarks
- wikidata_full: the wikidata table with landmark_id, item_id, supercategory...
- wikipedia_full: the wikipedia table with the properties and values on the wikipages
- uk_landmarks_cleaned: a cleaner version of uk_landmarks
    - height, elevation values converted to m
    - area values converted to km2
    - string values to lower
- uk/german_landmarks
    - all the uk/german landmarks with their respective properties and values, like written in the wikipages (different units...)
- dir:labels
    - labels for the wikidata ids of the property
- natural_human_filled_{...}:
    - missing_natural_or_human_made filled by gemma3:4b and gemini-2.5-pro
    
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
- german_landmarks_common.csv
    - only rows where wikidata and wikipedia/supercategory columns are the same 

## Statistics
- German subset landmarks (wikidata | wikipedia): 19221 | 5403
    - human_made: 9095 | 2199
    - natural: 3256 | 1399
    - missing 


Possible amount of categories (possible, might not be useful)
| Category    | Wikidata_human_made | Wikidata_natural | Wikipedia_human_made | Wikidata_natural_made |
| -- | -- | --| -- | -- | 
| all landmarks | 9095 | 3256 | 2199 | 1399 |
| country   | ...   |  ...  | ... | ... |
| instance_of     | 9089   | 3251   | 481  | 132 |
| located     | 8821    | 3152   | 954 | 828 |
| named | 2770 | 587 | 62 | 0 | 
| inception    | 2897   | 955   | 615 | 50 |
| elevation  | 278 | 1425 | 174 | 694 | 
| height | 519 |  7  | 178 | 694 | 
| area| 159 | 1425 | 56 | 292 | 
| ... | ... | ... | ... | ... | 

- based on the natural or human made split and the labels for each
- some landmarks do not have a natural_or_human_made value yet
- not much wikipedia information
- German Wikipedia has less Infoboxes than English Wikipedia for German landmarks

### Top 20 wikipedia infotables properties
![Alt text](./img/wikipedia_properties.png)

### Top 20 wikidata properties
![Alt text](./img/wikidata_properties.png)


### Miscellaneous
- Columns can have natural and human_made landmarks, e.g. human_made landmarks can have "elevation above sea level". This can be merge with height. 
- Wikipedia infotable are not consistent
