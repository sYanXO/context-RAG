import google.generativeai as genai
import time

# 1. Setup your API Key
genai.configure(api_key="your-gemini-api-key")
model = genai.GenerativeModel('gemini-2.5-flash')

# 2. Load the CLEANED document (Fixed!)
with open("plasma_clean.txt", "r") as f:
    whole_doc = f.read()

# 3. Simple Chunker (Splits by roughly 800 characters)
def get_chunks(text, size=800):
    return [text[i:i+size] for i in range(0, len(text), size)]

chunks = get_chunks(whole_doc)
contextualized_chunks = []

print(f"Processing {len(chunks)} chunks... this may take a minute.")

# 4. The Contextualization Loop
for i, chunk in enumerate(chunks):
    prompt = f"""
    <document>{whole_doc}</document>
    Here is a small chunk from the document:
    <chunk>{chunk}</chunk>
    
    Please provide a brief (1 sentence) context to situate this chunk within the document. 
    Focus on what specific aspect of plasma physics this chunk is discussing.
    Return ONLY the context sentence.
    """
    
    success = False
    while not success:
        try:
            response = model.generate_content(prompt)
            context = response.text.strip()
            
            # Combine the Context + Original Chunk
            full_smart_chunk = f"{context}\n{chunk}"
            contextualized_chunks.append(full_smart_chunk)
            
            print(f"Completed chunk {i+1}/{len(chunks)}")
            
            # Free tier limit: Wait a bit between calls to avoid errors
            time.sleep(15) 
            success = True # It worked! Break the while loop to move to the next chunk.
            
        except Exception as e:
            print(f"Rate limit hit! Cooling down for 30s before retrying chunk {i+1}...")
            time.sleep(30) # Wait, and the while loop will try this exact chunk again

# 5. Save the "Smart Chunks" to a new file
with open("smart_chunks.txt", "w") as f:
    for item in contextualized_chunks:
        f.write(item + "\n---\n")

print("Done! Your smart chunks are saved in smart_chunks.txt")