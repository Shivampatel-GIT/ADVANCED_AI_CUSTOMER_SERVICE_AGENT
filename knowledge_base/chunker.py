
def split_text(text, chunk_size=500, overlap=80):

    words = text.split()
    chunks = []

    step = chunk_size - overlap

    if step <= 0:
        raise ValueError("chunk_size must be greater than overlap")

    for start in range(0, len(words), step):

        chunk = words[start:start + chunk_size]

        if chunk:
            chunks.append(" ".join(chunk))

    return chunks
