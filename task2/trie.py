class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def put(self, key: str):
        node = self.root
        for char in key:
            node = node.children.setdefault(char, TrieNode())
        node.is_end_of_word = True

    def keys_with_prefix(self, prefix: str):
        def dfs(node, path):
            if node.is_end_of_word:
                result.append("".join(path))
            for char, child in node.children.items():
                dfs(child, path + [char])

        result = []
        node = self.root
        for char in prefix:
            if char not in node.children:
                return result
            node = node.children[char]

        dfs(node, list(prefix))
        return result