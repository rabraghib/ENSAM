def NPT(TX: str) -> int:
  if not TX:
    return 0
  return TX.count('.')

def NMT(TX: str) -> int:
  if not TX:
    return 0
  words = [word for word in TX.replace('.', ' ').split(' ') if word]
  return len(words)

def Txt_Tab(TX: str) -> list:
  if not TX:
    return []
  sentences = [s.strip() for s in TX.split('.') if s.strip()]
  return sentences

def Inv_Txt(TX: str) -> str:
  if not TX:
    return ""
  
  sentences = Txt_Tab(TX)
  return '. '.join(reversed(sentences)) + '.'

test_text = "Aujourd'hui c'est l'examen d'Algorithmique. Bonne chance. Chacun pour soi et Dieu pour tous."

print(f"Number of sentences: {NPT(test_text)}")
print(f"Number of words: {NMT(test_text)}")

sentences = Txt_Tab(test_text)
print("\nSentences array:")
for i, sentence in enumerate(sentences):
  print(f"TCH[{i}] = \"{sentence}\"")

inverted = Inv_Txt(test_text)
print(f"\nInverted text:\n{inverted}")