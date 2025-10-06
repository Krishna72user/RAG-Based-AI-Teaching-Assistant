from sentence_transformers import SentenceTransformer
import os
import pandas as pd
import json

model = SentenceTransformer("all-MiniLM-L6-v2")  # free model

jsons = os.listdir("json_chunks")
chunk_id = 0
id = 0
my_dicts = []
try:
    for js in jsons:
        with open(f"json_chunks/{js}") as f:
            content = json.load(f)    
        print(f"Creating embeddings for {js}")
        embeddings = model.encode([c['text'] for c in content['chunks']])
        for i,chunk in enumerate(content['chunks']):
            chunk['id'] = chunk_id
            chunk_id+=1
            chunk['embedding'] = embeddings[i].tolist()
            chunk['name'] = js.split(".")[0]
            my_dicts.append(chunk)
except Exception as e:
    print(e)

df = pd.DataFrame(my_dicts)
df.to_csv("data.csv",index=False)
