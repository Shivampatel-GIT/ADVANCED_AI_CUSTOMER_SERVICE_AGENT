
from pathlib import Path

POLICY_DIR = Path(__file__).parent / "policies"

def load_txt_files():

    documents = []

    for file_path in POLICY_DIR.glob("*.txt"):

        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

        documents.append({
            "source": file_path.name,
            "content": content
        })

    return documents


if __name__ == "__main__":

    docs = load_txt_files()

    for doc in docs:
        print("\nSource:", doc["source"])
        print("Content:", doc["content"])
