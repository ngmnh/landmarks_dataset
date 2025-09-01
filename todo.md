### To-Do List

# August 25, 2025

- [X] Set up a private GitHub repository and invite @OlgaOvcharenko
- [X] Check if there is a file with a direct mapping of image → landmark name  
  - ✅ If not, use the link extraction method
  - Prefer already extracted names if available in the dataset
- [X] Work with German landmarks subset  
  - ✅ Select a feasible subset of German sights  
- [ ] ⭕ Collect statistics on missing values in existing columns (Instance of, Natural, Human-made)  
  - Imputation comes later  
  - Current focus: data availability (where missing, by category, etc.)
- [X] Generate statistics of Wiki-available columns for German landmarks subset  
  - ✅ Create dictionary of column name → number of landmarks with that column  
  - 🔄 (upd: we need to do this later and per instanceof) Do this for **whole dataset** and by categories (natural vs. human-made) in a single run  
  - ✅Output can be plots or CSV with numbers
- [ ] ⭕ Check how to access original landmark page and table on Wikipedia  
  - Tables there might be more concise
- [X] Investigate Wiki columns of interest:  
  - Native Label/Name  
  - Made of  
  - Architect  
  - Architectural style  
  - (Explore availability of additional useful columns)
     
# Septempber 1, 2025
- [ ] For which landmarks the name is not available?
- [ ] Not all landmarks have "Instance of" from metadata - check comparability with Wikidata/Wikimedia/Wikipedia/metadata of the original dataset?  
  - [ ] Can we union if there are multiple "Instance of" values?
  - [ ] What are the differences between different sources in columns and in data?
  - [ ] Can we use one of Wikidata/Wikimedia/Wikipedia or all three have different information/subsets? Can we use this for error generation (e.g., enforce same style, then highlight mismatches)?
  - [ ] Compare also on the "Instance of" level of both dataset and Wikidata. Ensure that you evaluate on a subset that contains most of the unique values, e.g., parks, mountains, castles, and so on.
- [ ] Check if every sight has an infobox in **Wikipedia**  
  - So far, Wikidata seems to have more fields
- [ ] Compare Wikipedia, Wikidata, and Wikimedia for discrepancies, errors, and field differences
- [ ] Use differences between Wikidata and Wikipedia as a potential source of errors
  - [ ] Extract and show differences for a subset
  - [ ] Experiment with certain fields to test feasibility
- [ ] Query Wikipedia and collect statistics on fields and infobox presence for different "Instance of" categories, e.g., for a representative German sights subset
- [ ] Visualize statistics on subcategories
- [ ] ❓🔴 Extract location and neighboring cities from the Wikipedia coordinates field
  - [ ] Could later be used for location error introduction








# Symbols meaning
- ⭕ Task not started  
- ✅ Task complete  
- 🔴 Blocked (do not do/for later)
- 🔄 In progress
- ❓Question
