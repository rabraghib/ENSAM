

def analyse_text(text):
    # Analyse lexicale
    words = text.replace(",", " ").replace(".", " ").replace("!", " ").replace("?", " ").split() # On remplace les ponctuations par des espaces pour ne pas les compter comme partie des mots
    word_freq = {}
    total_length = 0
    palindromes = []
    for word in words:
        word_freq[word] = word_freq.get(word, 0) + 1
        total_length += len(word)
        if word == word[::-1]:
            palindromes.append(word)

    avg_word_length = total_length / len(words) if words else 0
    most_used_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)[:10]
    least_used_words = sorted(word_freq.items(), key=lambda x: x[1])[:10]

    # Analyse grammaticale
    sentences = text.split('.')
    num_sentences = len(sentences) - 1
    sentence_lengths = [len(sentence.split()) for sentence in sentences if sentence]
    punctuation = set([c for c in text if c in '.,;!?'])

    word_types = {'short': 0, 'medium': 0, 'long': 0}
    for word in words:
        if len(word) < 4:
            word_types['short'] += 1
        elif len(word) < 7:
            word_types['medium'] += 1
        else:
            word_types['long'] += 1

    # Rapports
    top_words = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)[:10]
    longest_sentences = sorted(sentences, key=len, reverse=True)[:2]
    unique_words = set(words)
    repeated_patterns = [word for word, count in word_freq.items() if count > 1]
    
    # Print
    print("Word Frequency:")
    print("\t" + "\n\t".join(f"{word}: {count}" for word, count in word_freq.items()))
    
    print("\nAverage Word Length:", avg_word_length)
    
    print("\nMost Used Words:")
    print(", ".join(f"{word}: {count}" for word, count in most_used_words))
    
    print("\nLeast Used Words:")
    print(", ".join(f"{word}: {count}" for word, count in least_used_words))
    
    print("\nPalindromes:")
    print(", ".join(palindromes))
    
    print("\nNumber of Sentences:", num_sentences)
    
    print("\nSentence Lengths:")
    print(", ".join(map(str, sentence_lengths)))
    
    print("\nPunctuation Used:")
    print(" - ".join(punctuation))
    
    print("\nWord Types (Short/Medium/Long):")
    print("\t" + "\n\t".join(f"{key}: {count}" for key, count in word_types.items()))
    
    print("\nTop 10 Words:")
    print("\t" + "\n\t".join(f"{word}: {count}" for word, count in top_words))
    
    print("\nLongest 2 Sentences:")
    print("\t" + "\n\t".join(longest_sentences))
    
    print("\nVocabulary Diversity (Unique Words):", len(unique_words))
    
    print("\nRepeated Patterns:")
    print("\t" + "\n\t".join(repeated_patterns))


text = input("Text to analyse: ")

analyse_text(text)
