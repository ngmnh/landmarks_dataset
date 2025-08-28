import numpy as np
import duckdb
import requests
import mwclient
import csv
import urllib
import urllib.parse 

con = duckdb.connect()
source = './data/train_label_to_hierarchical.csv'

# Reduce dataset for testing
N = 50
con.execute(f"""create table table01 as select * from read_csv('{source}') limit ? """, [N])


con.execute('alter table table01 add column item_id varchar(30)')
con.execute('alter table table01 add column country varchar(30)')


# save wikimedia category urls into a list
urls = con.sql(f"""select category from table01 """).fetchall()
urls = [u[0] for u in urls]
print(f'amount of urls: {len(urls)}')

# mwclient instead of requests 
user_agent = 'CoolBot/0.0 (https://example.org/coolbot/; coolbot@example.org) generic-library/0.0'

site =mwclient.Site('commons.wikimedia.org/', clients_useragent=user_agent)
succ = 0
total = 0
failed = 0
failed_urls = []
for url in urls:
    # mwclient automatically needs format: Category:{Sight} here
    sight = url.split('/wiki/')
    # print(sight)
    title = urllib.parse.unquote(sight[1])  
    result = site.api('query', prop='pageprops', titles=title, format='json')
    # print(result)
 
    page = list(result['query']['pages'].values())[0]
    # print(page)
    # qid = page.get('pageprops', {}).get('wikibase_item')
    item_id = page.get('pageprops', {}).get('wikibase_item')
    # print(f"""{qid}""")
    # print(qid)
    total +=1
    if item_id != None:
        con.execute("update table01 set item_id = ? where category = ? ",[item_id, url])
        succ += 1
    else:
        failed +=1
        failed_urls.append(url)
    if succ % 10 == 0:
        con.execute("COPY table01 TO './data/test_item.csv' (HEADER, DELIMITER ',')")
        print(f'item: total: {total}, succ: {succ}')
     
con.execute("COPY table01 TO './data/test_item.csv' (HEADER, DELIMITER ',')")
print(f'item: total: {total}, succ: {succ}')
con.close()
print()

#        total: 50256, failed: 11986
# failed qid: http://commons.wikimedia.org/wiki/Category:Schloss_Sch%C3%B6nhausen
# failed qid: http://commons.wikimedia.org/wiki/Category:%C3%89glise_Saint-Jean_(Li%C3%A8ge)
# failed qid: http://commons.wikimedia.org/wiki/Category:%C3%96ringesj%C3%B6n
# total: 50269, failed: 11989
# failed qid: http://commons.wikimedia.org/wiki/Category:%C3%98rum_Kirke_(Br%C3%B8nderslev_Kommune)
# failed qid: http://commons.wikimedia.org/wiki/Category:Mus%C3%A9e_Automobile_Reims_Champagne
# total: 50281, failed: 11991
# failed qid: http://commons.wikimedia.org/wiki/Category:Mus%C3%A9e_national_de_la_Marine
# total: 50292, failed: 11992
# failed qid: http://commons.wikimedia.org/wiki/Category:Bas%C3%ADlica_Nuestra_Se%C3%B1ora_de_Itat%C3%AD 
# 203093 sights total
  
"""extract the properties of each wikidata item"""

con = duckdb.connect()
source = './data/test_item.csv'
N = 1000
# con.execute(f"""create table subset_01 as select * from read_csv('{source}') limit ? """, [N])
con.execute(f"""create table table01 as select * from read_csv('{source}') """ )


# .fetchall returns list of tuples
item_ids = con.sql(f"""select item_id from table01 where item_id is not null """).fetchall()
item_ids = [i[0] for i in item_ids]
print(f'amount of items: {len(item_ids)}')
property_id_count = {}

# mwclient easier: site = mwclient.Site('en.wikipedia.org', clients_useragent=user_agent)
# user_agent = 'CoolBot/0.0 (https://example.org/coolbot/; coolbot@example.org) generic-library/0.0'
# site =mwclient.Site('commons.wikimedia.org/', clients_useragent=user_agent)

"""requests instaed of mwclient"""
api_url = "https://www.wikidata.org/w/api.php"

succ = 0
total = 0
failed = 0
failed_items = []

for item_id in item_ids:
    total +=1
    params = {
        "action": "wbgetentities",
        # claims aka statements
        "props": "claims",
        "ids": item_id,
        "format": "json"
    }

    headers = {
        "User-Agent": "CoolBot/0.0 (https://example.org/coolbot/; coolbot@example.org)"
    }
    response = requests.get(api_url, params=params, headers=headers)
    data = response.json()
    # print(f'{data}\n')
    claims = data.get("entities", {}).get(item_id, {}).get("claims", {})
    # print(f'{claims}\n')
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
            writer.writerow(['property', 'count'])  # header
            for property_id, count in property_id_count.items():
                writer.writerow([property_id, count])

with open('./data/test_property.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['property', 'count'])  # header
    for property_id, count in property_id_count.items():
        writer.writerow([property_id, count])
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
    # print(f'{data}\n')
    value = data.get("entities", {}).get(pid, {}).get("labels", {}).get("en", {}).get("value")
    # print(f'{value}\n')
    if value != None:
        con.execute("update table01 set label = ? where property = ? ",[value, pid])
        succ += 1
    if succ % 10 == 0:
        # con.execute("COPY subset_01 TO './datasets/subset_01.csv' (HEADER, DELIMITER ',')")
        print(f'labels: total: {total}, succ: {succ}\n')




con.execute("COPY table01 TO './data/most_common_properties.csv' (HEADER, DELIMITER ',')")