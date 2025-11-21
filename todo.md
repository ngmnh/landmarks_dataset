### To-Do List

# Start (official) 29.09.2025
# Deadline 16.02.2026

# August 25, 2025

- [X] Set up a private GitHub repository and invite @OlgaOvcharenko
- [X] Check if there is a file with a direct mapping of image → landmark name  
  - ✅ If not, use the link extraction method
  - Prefer already extracted names if available in the dataset
- [X] Work with German landmarks subset  
  - ✅ Select a feasible subset of German sights  
- [X] ✅ Collect statistics on missing values in existing columns (Instance of, Natural, Human-made)  
  - Imputation comes later  
  - Current focus: data availability (where missing, by category, etc.)
- [X] Generate statistics of Wiki-available columns for German landmarks subset  
  - ✅ Create dictionary of column name → number of landmarks with that column  
  - 🔄 (upd: we need to do this later and per instanceof) Do this for **whole dataset** and by categories (natural vs. human-made) in a single run  
  - ✅Output can be plots or CSV with numbers
- [X] Check how to access original landmark page and table on Wikipedia  
  - Tables there might be more concise
- [X] Investigate Wiki columns of interest:  
  - Native Label/Name  
  - Made of  
  - Architect  
  - Architectural style  
  - (Explore availability of additional useful columns)
     
# September 1, 2025
- [X] For which landmarks the name is not available? (Some landmarks can not get the page, deleted page and so on. We can try cia API)
- [ ] Not all landmarks have "Instance of" from metadata - check comparability with Wikidata/Wikimedia/Wikipedia/metadata of the original dataset?  
  - [X] Can we union if there are multiple "Instance of" values?
  - [X] What are the differences between different sources in columns and in data?
  - [X] 🔄 Can we use one of Wikidata/Wikimedia/Wikipedia or all three have different information/subsets? Can we use this for error generation (e.g., enforce same style, then highlight mismatches)?
  - [ ] Compare also on the "Instance of" level of both dataset and Wikidata. Ensure that you evaluate on a subset that contains most of the unique values, e.g., parks, mountains, castles, and so on.
- [X] Check if every sight has an infobox in **Wikipedia**  (86K/108K English landmarks)
  - So far, Wikidata seems to have more fields
- [X] Compare Wikipedia, Wikidata, and Wikimedia for discrepancies, errors, and field differences
- [ ] Use differences between Wikidata and Wikipedia as a potential source of errors
  - [X] 🔄 Extract and show differences for a subset (Did for architectual style, use later for errors)
  - [ ] Experiment with certain fields to test feasibility
- [X] Query Wikipedia and collect statistics on fields and infobox presence for different "Instance of" categories, e.g., for a representative German sights subset
  - [X] 🔄 Try for more
- [ ] ❓🔴 Extract location and neighboring cities from the Wikipedia coordinates field
  - [ ] Could later be used for location error introduction


# September 8, 2025
- [X] Can we extract non-English tables if available in non-English. How difficult is it engineering-wise?
  - [ ] ❓(Olga) Should we translate everything into English?
- [ ] Merge (use both) Wikipedia and Wikidata to extract information
  - [X] Find which columns of Wikipedia and Wikidata can be combined together, see statistics.
  - [ ] Build correspondace and try to extract unified information.
- [X] Try to get landmarks withput item_id via API
- [ ] ❓How many German landmarks will be made to the dataset? 12K? 19317 have Wikidata page.
- [ ] Impute supercategory and fix via Wikipedia and Wikidata. Compare to actual supercategory.
  - [ ] ❓Use `supercategory` and `value` (Wikidata) for errors. Similarity can be used to detect `Monument in Poland` vs `Monument of Poland`.
- [ ] Impute `human_made_or_natural` column
- [X] Decide on sub-datasets "topics" and which columns for which sub-dataset (natural, archeology, buildings, and so on)
- [ ] Visualize statistics on subcategories (build a full instance_of from all sources, then calculate unique value in the full and German subset, aka German has 20 parks and full has 50 parks). 


# September 15, 2025
- [X] Design which columns will be in both subsets, human-made and natural
- [X] Extract if available


# September 15, 2025
- [X] Extract architectural style for human-made
- [X] English landmarks + statistics
- [X] LLM-code with `litellm` to extract missing features (we might try ollama, gpt, gemini)
- [X] Full matches based on Jaccard similarity, Levenstein distance, cosine similarity
- [ ] Start thinking how to introduce errors

# October 6, 2025
- [X] English landmarks + statistics
- [ ] LLM dictionaries to clean up all columns
- [X] Full matches based e.g. cosine similarity with word2vec embeddings to compare different data sources (and within the the column but later)

# October 20, 2025
- [ ] Try to fill missing values where it makes sense and where you see can check that it does a good job (Olga should do it too)
- [ ] Bring all columns to consistent format (church building, church buildingS)
- [ ] Goal is to have 6 files that can be merged with himan-made and natural landmarks. Files should contain only necessary columns.
- [X] Try to evaluate what LLM does with embeddings + cosine similarity
- [X] Compare if embeddings + cosine similarity are doing similarly to you

# November 14, 2025
- [ ] To remove words like style and bring to the same structure, check stemming, lemmatization, removal of stop words.
- [ ] Use a full row and `litellm.batch_completion`. If one of two values is not available, do not ask LLM and out existing value.
- [ ] Impute natural/human-made with AutoGluon
- [ ] Share link to CSV file (maybe once you have reworked them)

# November 21, 2025
- [ ] Check for rows where new words were introduced
- [ ] Try GPT 4.1, or 5mini that is smaller
- [ ] Check country, located_at for semantic duplicates like USA, US, United States, United States of America, America.
- [ ] Check instances with very big and very small (or even 0.0) area
- [ ] List of errors from your extraction experience
- [ ] Play around with error


 Errors:
 - Wrong style
 - Wrong system inch-cm or WP-WD differences for height

# Symbols meaning
- ⭕ Task not started  
- ✅ Task complete  
- 🔴 Blocked (do not do/for later)
- 🔄 In progress
- ❓Question
