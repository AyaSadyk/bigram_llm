import string
import random

corpus = '''TODO: add corpus'''

def words(s):
  """
  Returns all the words in a string.
  """
  return s.split()

assert words("a b c") == ["a", "b", "c"]
assert words("123 456") == ["123","456"]

def canonicalize(s):
  """
  Returns in lower case and removes punctuation.
  """
  lower_s = s.lower()
  translation_table = str.maketrans('', '', string.punctuation)
  return lower_s.translate(translation_table)

assert canonicalize("A. B! C-") == "a b c"

def count_each_element(list_of_words):
  map = dict()
  for word in list_of_words:
    if word not in map:
      map[word] = 0
    map[word] = map[word] + 1
  return map

def top_k(d, k):
  list_of_tuples = d.items()
  l = sorted(list_of_tuples, key=lambda t: t[1], reverse=True)
  return l[:k]

def sample(elements, probabilities):
  return random.choices(elements, weights=probabilities, k=1)[0]

def probabilities_of_words(d):
  sum = 0
  probabilities_dict = dict()
  for k in d:
    sum = sum + d[k]
  for i in d:
    probabilities_dict[i] = d[i] / sum
  return probabilities_dict

def sample_word(d):
  l1 = []
  l2 = []
  for k, v in d.items():
    l1.append(k)
    l2.append(v)
  return sample(l1,l2)

def count_each_bigram(w):
  list_of_tuples = []
  for i in range(len(w)-1):
    t = (w[i], w[i+1])
    list_of_tuples.append(t)
  return list_of_tuples

def filter_bigrams(word,d):
  filtered_d = {}
  for key in d:
    if key[0] == word:
      filtered_d[key[1]] = d[key]
  return filtered_d

def generate(word,num,d):
  words = [word]
  for i in range(num):
    filtered = filter_bigrams(word,d)
    word = sample_word(probabilities_of_words(filtered))
    words.append(word)
  return ' '.join(words)

lower_corpus = canonicalize(corpus)
splitting_corpus = words(lower_corpus)
word_counts = count_each_element(splitting_corpus)
p = probabilities_of_words(word_counts)
bigrams = count_each_bigram(splitting_corpus)
bigram_counts = count_each_element(bigrams)
generate("TODO", 100, bigram_counts)
