import os
import json

NODES = ["nodes/node1", "nodes/node2", "nodes/node3"]

def split_file(data, chunk_size=1024):
    return [data[i:i+chunk_size] for i in range(0, len(data), chunk_size)]

def store_blocks(filename, blocks):
    metadata = {"filename": filename, "blocks": []}

    base_dir = os.getcwd()
    metadata_path = os.path.join(base_dir, "metadata.json")

    for i, block in enumerate(blocks):
        node = NODES[i % len(NODES)]
        full_node_path = os.path.join(base_dir, node)

        os.makedirs(full_node_path, exist_ok=True)

        path = os.path.join(full_node_path, f"{filename}_block{i}.bin")

        with open(path, "wb") as f:
            f.write(block)

        metadata["blocks"].append(path)

    with open(metadata_path, "w") as f:
        json.dump(metadata, f)


def retrieve_blocks():
    base_dir = os.getcwd()
    metadata_path = os.path.join(base_dir, "metadata.json")

    if not os.path.exists(metadata_path):
        return b"", "no_file.txt"

    with open(metadata_path, "r") as f:
        metadata = json.load(f)

    data = b''
    for path in metadata["blocks"]:
        if os.path.exists(path):
            with open(path, "rb") as f:
                data += f.read()

    return data, metadata["filename"]