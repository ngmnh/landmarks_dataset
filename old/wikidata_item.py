import numpy as np
import duckdb
import requests
import mwclient
import csv
import urllib
import urllib.parse 

db = "wikidata_id.db"
con = duckdb.connect("wikidata_item.db")

source = './data/index_label_to_hierarchical.csv'
target = './data/item_batch.csv'

"""Collect the wikidata item_id based on the wikimedia url
currently for whole data, not limited to Germany"""

con.execute(f"""create table if not exists table01 as select * from read_csv('{source}')  """ )

# create new columns
con.execute('alter table table01 add column item_id varchar(30)')
con.execute('alter table table01 add column country varchar(30)')


# save wikimedia category urls into a list
urls = con.sql(f"""select category from table01 where item_id is null""").fetchall()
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

# checkpoint_file = "./progress.txt"

# # load last position if exists
# try:
#     with open(checkpoint_file, "r") as f:
#         start_idx = int(f.read().strip())
# except FileNotFoundError:
#     start_idx = 0

# print(f"Resuming from index {start_idx}")

# batch_urls = urls[start_idx:]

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
        con.execute(f"COPY table01 TO '{target}' (HEADER, DELIMITER ',')")
        # with open(checkpoint_file, "w") as f:
        #     f.write(str(start_idx+1))

        print(f'item: total: {total}, succ: {succ}')

     
con.execute(f"COPY table01 TO '{target}' (HEADER, DELIMITER ',')")
print(f'item: total: {total}, succ: {succ}\n')
con.close()

# write failed into txt for later 
with open('./failed_urls.txt', 'w', encoding='utf-8') as f:
    for item in failed_urls:
        f.write(f"{item}\n")

# item: total: 67933, succ: 65945