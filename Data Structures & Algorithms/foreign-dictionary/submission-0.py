class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        # go through each word
        # within each word, union find the letters e.g. h - r - n, h - r - f
        #
        adj_list = defaultdict(set)

        for i in range(len(words)-1):
            word1 = words[i]
            word2 = words[i + 1]
            valid = False

            for i in range(min(len(word1), len(word2))):
                if word1[i] != word2[i]:
                    adj_list[word1[i]].add(word2[i])
                    valid = True
                    break

            if not valid and len(word1) > len(word2): return ""

        unique_chars = set("".join(words))
        indegree = {char: 0 for char in unique_chars}

        for char in adj_list:
            for neighbour in adj_list[char]:
                indegree[neighbour] += 1

        q = deque([char for char in indegree if indegree[char] == 0])
        res = []

        while q:
            node = q.popleft()
            res.append(node)

            for nei in adj_list[node]:
                indegree[nei] -= 1

                if indegree[nei] == 0:
                    q.append(nei)
        
        if len(res) != len(unique_chars):
            return ""
        return ''.join(res)


        
        