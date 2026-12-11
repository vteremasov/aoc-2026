class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True

    def search(self, word: str) -> bool:
        cache = None
        node = self.root
        for char in word:
            if char == '*':
                cache = node.children
            elif cache is not None:
                if char in cache:
                    node = cache[char]
                    cache = None
                else:
                    return False
            elif char not in node.children:
                return False
            else:
                node = node.children[char]

        if cache is not None:
            return any(child.is_end for child in cache.values())

        return node.is_end

    def starts_with(self, prefix: str) -> bool:
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True


def main():
    trie = Trie()
    trie.insert("cats")
    trie.insert("cat")

    print(trie.search("cat"))
    print(trie.search("car"))
    print(trie.search("ca*"))
    print(trie.search("c*ts"))
    print(trie.search("cats"))
    print(trie.search("cate"))


if __name__ == "__main__":
    main()
