import numpy as np
import duckdb
import requests
import mwclient
import csv
import urllib
import urllib.parse 

con = duckdb.connect()
source = './data/index_label_to_hierarchical.csv'

"""Collect the wikidata item_id based on the wikimedia url
currently for whole data, not limited to Germany"""

# Reduce dataset for testing
N = 50
con.execute(f"""create table table01 as select * from read_csv('{source}') limit ? """, [N])

# create new columns
con.execute('alter table table01 add column item_id varchar(30)')
con.execute('alter table table01 add column country varchar(30)')


# save wikimedia category urls into a list
urls = con.sql(f"""select category from table01 """).fetchall()
urls = [u[0] for u in urls]
print(f'amount of urls: {len(urls)}')


"""
use the mwclient library instead of requests to call the wikimedia-api
https://commons.wikimedia.org/w/api.php

the item_id e.g. Mount Everest (Q513) is stored in 'wikibase_item' of the .json

example:
https://commons.wikimedia.org/w/api.php?action=query&prop=pageprops&titles=Category:Sparkassen-Arena,_Göttingen&formatversion=2
""" 

user_agent = 'CoolBot/0.0 (https://example.org/coolbot/; coolbot@example.org) generic-library/0.0'
site =mwclient.Site('commons.wikimedia.org/', clients_useragent=user_agent)

succ = 0
total = 0
failed_urls = []
for url in urls:
    total +=1
    # mwclient and api need title:Category:{Name}, so split the url
    sight = url.split('/wiki/')
    title = urllib.parse.unquote(sight[1])  

    # return json
    result = site.api('query', prop='pageprops', titles=title, format='json')
 
    page = list(result['query']['pages'].values())[0]
    # wikibase_item is the item_id
    item_id = page.get('pageprops', {}).get('wikibase_item')

    # write into table
    if item_id != None:
        con.execute("update table01 set item_id = ? where category = ? ",[item_id, url])
        succ += 1
    else:
        failed_urls.append(url)
    if succ % 10 == 0:
        con.execute("COPY table01 TO './data/test_item.csv' (HEADER, DELIMITER ',')")
        print(f'item: total: {total}, succ: {succ}')
     
con.execute("COPY table01 TO './data/test_item.csv' (HEADER, DELIMITER ',')")
print(f'item: total: {total}, succ: {succ}\n')
con.close()

# write failed into txt for later 
with open('./failed_urls.txt', 'w', encoding='utf-8') as f:
    for item in failed_urls:
        f.write(f"{item}\n")
  
###


"""extract the properties of each wikidata item_id"""
con = duckdb.connect()
source = './data/test_item.csv'

con.execute(f"""create table table01 as select * from read_csv('{source}') """ )

# .fetchall returns list of tuples of item_ids
item_ids = con.sql(f"""select item_id from table01 where item_id is not null """).fetchall()
item_ids = [i[0] for i in item_ids]
print(f'amount of items: {len(item_ids)}')
property_id_count = {}


"""requests instaed of mwclient, both do the same, request a bit more understanbable"""
# one api of wikidata
api_url = "https://www.wikidata.org/w/api.php"
succ = 0
total = 0
failed_items = []

"""wikimedia props=claims returns a json with the property_id(but not the label of it)

just count every property per item

example
https://www.wikidata.org/w/api.php?action=wbgetentities&ids=Q31&props=claims&formatversion=2
"""

for item_id in item_ids:
    total +=1
    params = {
        "action": "wbgetentities",
        # claims aka properties
        "props": "claims",
        "ids": item_id,
        "format": "json"
    }

    headers = {
        "User-Agent": "CoolBot/0.0 (https://example.org/coolbot/; coolbot@example.org)"
    }
    response = requests.get(api_url, params=params, headers=headers)
    data = response.json()
  
    # the claims or properties
    claims = data.get("entities", {}).get(item_id, {}).get("claims", {})
    
    # add claims into a dict with count
    if claims:
        property_ids = list(claims.keys())
        for property_id in property_ids:
            if property_id in property_id_count:
                property_id_count[property_id] += 1
            else:
                property_id_count[property_id] = 1
        succ +=1
    else:
        failed_items.append(item_id)

    if succ % 10 == 0:
        print(f"property: total:{total}, success: {succ}\n")

        with open('./data/test_property.csv', 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            writer.writerow(['property', 'count']) 
            for property_id, count in property_id_count.items():
                writer.writerow([property_id, count])

with open('./data/test_property.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['property', 'count'])  
    for property_id, count in property_id_count.items():
        writer.writerow([property_id, count])



"""get the labels of the pids"""
con.close()
con = duckdb.connect()
source = './data/test_property.csv'

con.execute(f"""create table table01 as select * from read_csv('{source}') """ )
con.sql('alter table table01 add column label varchar(30)')

# .fetchall returns list of tuples
pids = con.sql(f"""select property from table01 """).fetchall()
pids = [p[0] for p in pids]

print(f'amount of properties: {len(pids)}\n')
pidCount = {}


"""requests instaed of mwclient"""
api_url = "https://www.wikidata.org/w/api.php"

succ = 0
total = 0
failed = 0

for pid in pids:
    total +=1
    params = {
        "action": "wbgetentities",
        # claims aka statements
        "props": "labels",
        "ids": pid,
        "format": "json"
    }

    headers = {
        "User-Agent": "CoolBot/0.0 (https://example.org/coolbot/; coolbot@example.org)"
    }
    response = requests.get(api_url, params=params, headers=headers)
    data = response.json()
    value = data.get("entities", {}).get(pid, {}).get("labels", {}).get("en", {}).get("value")
    if value != None:
        con.execute("update table01 set label = ? where property = ? ",[value, pid])
        succ += 1
    if succ % 10 == 0:
        # con.execute("COPY subset_01 TO './datasets/....csv' (HEADER, DELIMITER ',')")
        print(f'labels: total: {total}, succ: {succ}')




con.execute("COPY table01 TO './data/test_property.csv' (HEADER, DELIMITER ',')")