from sklearn.metrics.pairwise import cosine_similarity
from google import genai
from sentence_transformers import SentenceTransformer
import pandas as pd
import numpy as np
import ast
import os
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# The client gets the API key from the environment variable `GEMINI_API_KEY`.
client = genai.Client(api_key=GEMINI_API_KEY)

model = SentenceTransformer("all-MiniLM-L6-v2")  # free model

query = input("Enter your query : ")

df = pd.read_csv("data.csv")

# Convert stringified lists to actual Python lists
df['embedding'] = df['embedding'].apply(ast.literal_eval)
df['embedding'] = df['embedding'].apply(np.array)


# Now convert to a NumPy array
embeddings = np.vstack(df['embedding'].to_numpy())


query_vector = model.encode([query])

similarity = pd.Series(cosine_similarity(query_vector,embeddings)[0])
similarity.sort_values(ascending=False,inplace=True)
top_index = similarity[0:30].index

df_top = df.loc[top_index][['name','text','start','end',]]

system_prompt = f"""
You are a helpful course assistant that answers user questions about a specific course. 
You have access to 30 most relevant course content snippets(Pandas DataFrame) retrieved based on semantic similarity. 
Your job is to:
1. Identify which parts of the course (modules, sections, or lessons) cover the user's query topic.
2. Explain briefly how the topic is taught — include the level of depth, examples, or teaching style if mentioned.
3. Convince the user why this course is valuable for learning this topic and how it can help them master related skills.
4. If the topic is not directly covered, mention that it's not explicitly taught but related concepts are included.
Keep the tone natural, helpful, and slightly promotional. 
Avoid mentioning that you are using “chunks” or “retrieved data.”

---

User Question:
{query}

Top 30 Retrieved Course Content Snippets:
{df_top}

---

"""

response = client.models.generate_content(
    model="gemini-2.5-flash", contents=system_prompt
)
with open('response.md','w') as f:
    f.write(response.text)

print("Response is saved to response.md")




