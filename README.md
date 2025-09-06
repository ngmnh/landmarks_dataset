
### landmarks dataset
### most common properties

![alt text](./img/german_properties.png)

some properties are manully left out



## Access Information of Wiki
There are APIs for Wikimedia Commons(the main source of the Landmarks Dataset), Wikipedia and Wikidata
### Wikimedia Commons:
https://commons.wikimedia.org/w/api.php? <br>
From the categories page
http://commons.wikimedia.org/wiki/Category:Brandenburg_Gate <br>
we want to get the Wikidata QID, which is the "wikibase_item" in this case\
[Example: Brandenburg Gate](https://commons.wikimedia.org/w/api.php?action=query&prop=pageprops&titles=Category:Brandenburg_Gate&redirects)

We can parse in json or other formats.
We can query up to 50 titles at once, separated by "|"

### Wikidata API
https://www.wikidata.org/w/api.php? \
To get the properties, information of Wikidata entities we can use \
https://www.wikidata.org/w/api.php?action=wbgetentities&ids=Q82425|Q20145%7CQ2425%7CQ13%7CQ1%7CQ5&props=claims

- props=claims: include the prop and the value, but only with the ID not the label
- props=labels: returns the labels of the ID, for both properties and entities

### Wikipedia API
https://en.wikipedia.org/w/api.php? \
To get wikitext of the first section, including the infobox of the Wikipedia article we can use: \
https://en.wikipedia.org/w/api.php?action=query&prop=revisions&rvprop=content&format=jsonfm&titles=Brandenburg%20Gate&rvsection=0&redirects

-The Infobox wikitext uses templates, which can have information sourced from wikidata, or default values, if not explicitly changed, therefore some information may be missing.

## 
Item_ID: The Wikidata identifier for entities
Property_ID: The Wikidata identifier for properties




