import hashlib
import time

class Block:
    def __init__(self, index, data, previous_hash):
        self.index = index
        self.timestamp = time.time()
        self.data = data
        self.previous_hash = previous_hash
        self.hash = self.calculate_hash()

    def calculate_hash(self):
        content = str(self.index) + str(self.timestamp) + str(self.data) + str(self.previous_hash)
        return hashlib.sha256(content.encode()).hexdigest()

class Blockchain:
    def __init__(self):
        self.chain = [self.create_genesis_block()]

    def create_genesis_block(self):
        return Block(0, "Genesis Block", "0")

    def add_block(self, data):
        previous = self.chain[-1]
        new_block = Block(len(self.chain), data, previous.hash)
        self.chain.append(new_block)

    def get_block(self, index):
        if 0 <= index < len(self.chain):
            return self.chain[index]
        return None

    def print_chain(self):
        for block in self.chain:
            print(f"Index: {block.index}, Data: {block.data}, Hash: {block.hash}, Prev: {block.previous_hash}")

if __name__ == "__main__":
    blockchain = Blockchain()
    blockchain.add_block("First block data")
    blockchain.add_block("Second block data")
    blockchain.print_chain()
