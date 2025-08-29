import numpy as np
import duckdb
import requests
import mwclient
import csv
import urllib
import urllib.parse 

"""extract the properties of each wikidata item_id"""
con = duckdb.connect("wikidata_property.db")
source = './data/qid.csv'
target = './data/pid.csv'

con.execute(f"""create table qid as select * from read_csv('{source}') """ )

# .fetchall returns list of tuples of item_ids
item_ids = con.sql(f"""select item_id from qid where item_id is not null """).fetchall()
item_ids = [i[0] for i in item_ids]
print(f'amount of items: {len(item_ids)}')
property_id_count = {}

# con.close()

con.execute(f"""create table if not exists pid (property varchar(30) primary key, count int)""" )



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

    if succ % 1000 == 0:
        print(f"property: total:{total}, success: {succ}")

        for property_id, count in property_id_count.items():
            con.execute("""INSERT INTO pid VALUES (?, ?) on conflict
                        do update set count = excluded.count""", [property_id, count])

# with open('./data/pid.csv', 'w', newline='', encoding='utf-8') as f:
#     writer = csv.writer(f)
#     writer.writerow(['property', 'count'])  
#     for property_id, count in property_id_count.items():
#         writer.writerow([property_id, count])
con.execute("COPY pid TO './data/pid.csv' (HEADER, DELIMITER ',')")
print(f"property: total:{total}, success: {succ}\n")


"""get the labels of the pids"""
# con.close()
# con = duckdb.connect()
# source = './data/pid.csv'

# con.execute(f"""create table table01 as select * from read_csv('{source}') """ )
try:
    con.execute("alter table pid add column label varchar(30)")
except Exception as e:
    print("Column already exists", e)


# .fetchall returns list of tuples
pids = con.sql(f"""select property from pid """).fetchall()
pids = [p[0] for p in pids]

print(f'amount of properties: {len(pids)}')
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
        con.execute("update pid set label = ? where property = ? ",[value, pid])
        succ += 1
    if succ % 100 == 0:
        # con.execute("COPY subset_01 TO './datasets/....csv' (HEADER, DELIMITER ',')")
        print(f'labels: total: {total}, succ: {succ}')




con.execute("COPY pid TO './data/pid.csv' (HEADER, DELIMITER ',')")
con.close()