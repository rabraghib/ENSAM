
def analyse_text(text):
    # Analyse lexicale

    # Replace ponctuation par des espaces avant...
    words = text.replace(",", " ").replace(".", " ").replace("!", " ").replace("?", " ").split()
    word_freq = {}
    total_length = 0
    palindromes = []
    for word in words:
        word_freq[word] = word_freq.get(word, 0) + 1
        total_length += len(word)
        if word == word[::-1]:
            palindromes.append(word)

    longeur_moyenne = total_length / len(words)
    most_used = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)[:10]
    least_used = sorted(word_freq.items(), key=lambda x: x[1])[:10]

    print("Frequency:")
    print("\t" + "\n\t".join(f"{word}: {count}" for word, count in word_freq.items()))
    print("\nLongeur Moyenne des mots:", longeur_moyenne)

    print("\nMots plus utilises:")
    print(", ".join(f"{word}: {count}" for word, count in most_used))

    print("\nMots moins utilises:")
    print(", ".join(f"{word}: {count}" for word, count in least_used))

    print("\nPalindromes:")
    print(", ".join(palindromes))

    # Analyse Grammatical
    phrases = list(map(lambda p: p.strip(), text.split(".")))
    nombre_phrases = len(phrases)
    phrases_longeur = {}
    for phrase in phrases:
        phrases_longeur[phrase] = len(phrase)
    punctuations = set([c for c in text if c in '.,;!?'])

    print("\nNombre des phrases:", nombre_phrases)

    print("\nLonguer des phrases:")
    print("\t" + "\t\n".join(map(lambda p: f"{p[0]}: {p[1]}", phrases_longeur.items())))

    print(f"\nPunctuation: {" ".join(punctuations)}")

    # Rapports
    top_10_mots = sorted(word_freq.items(), key=lambda x: x[1], reverse=True)[:10]
    phrases_plus_longues = list(sorted(phrases, key=len, reverse=True))

    print("\nTop 10 Mots:")
    print("\t" + "\n\t".join(f"{word}: {count}" for word, count in top_10_mots))

    print("\nLes phrases les plus longues:")
    print("\t" + "\n\t- ".join(phrases_plus_longues))


text = "Lorem ipsum dolor sit amet, consectetur adipiscing elit, sed do eiusmod tempor incididunt? ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation! ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in: reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum."

analyse_text(text)