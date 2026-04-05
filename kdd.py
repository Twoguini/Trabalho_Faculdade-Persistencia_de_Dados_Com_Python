import time

def comesBefore(firstWord, scndWord):
  '''Checks if the first word comes before the second'''
  shorterRange = len(firstWord) if len(firstWord) < len(scndWord) else len(scndWord) 

  for i in range(shorterRange):
    if(ord(firstWord[i].casefold()) < ord(scndWord[i].casefold()) ):
      return True
    elif(ord(firstWord[i].casefold()) > ord(scndWord[i].casefold())):
      return False
  
  if(len(firstWord) < len(scndWord)):
    return True
  elif(firstWord.casefold() == scndWord.casefold()):
    for i in range(shorterRange):
      if(ord(firstWord[i]) > ord(scndWord[i])):
        return False
      elif(ord(firstWord[i]) < ord(scndWord[i])):
        return True
  return False

def pySort(words):
  sortStartTime = time.perf_counter()
  words.sort(key=str.casefold) # there is a funny thing here -:> with str.casefold for ignore lower ans upper cases, the proccess ends 0.000006s later
  sortEndTime = time.perf_counter()
  return sortEndTime - sortStartTime

def bubbleSort(words):
  sortStartTime = time.perf_counter()
  isSorted = False
  
  while isSorted != True:
    isSorted = True
    for i in range(len(words)-1):
      if(words[i] == words[i+1]):
        continue
      elif(comesBefore(words[i], words[i+1]) != True):
        words[i], words[i+1] = words[i+1], words[i]
        isSorted = False

  sortEndTime = time.perf_counter()
  return sortEndTime - sortStartTime

def selectionSort(words):
  sortStartTime = time.perf_counter()

  for i in range(len(words)):
    beforeIndex = i
    for ind in range(i, len(words)):
      if(words[beforeIndex] == words[ind]):
        continue
      elif(comesBefore(words[beforeIndex], words[ind]) != True):
        beforeIndex = ind
    if(beforeIndex != i):
      words[i], words[beforeIndex] = words[beforeIndex], words[i]

  sortEndTime = time.perf_counter()
  return sortEndTime - sortStartTime

def comparison(words):
  pySortWords = words.copy()
  bubbleSortWords = words.copy()
  selectionSortWords = words.copy()

  pySortTime = pySort(pySortWords)
  bubbleSortTime = bubbleSort(bubbleSortWords)
  selectionSortTime = selectionSort(selectionSortWords)

  print(f'Word List Before Sorting: \n{words}\n')
  print('---------- Starting Comparison ----------\n\n')
  print('- PySort:\n')
  print(f'-- Sorted List: \n{pySortWords}\n')
  print(f'-- Sorting Time: {pySortTime:.6f}\n\n')
  
  print('- Bubble Sort:\n')
  print(f'-- Sorted List: \n{bubbleSortWords}\n')
  print(f'-- Sorting Time: {bubbleSortTime:.6f}\n\n')

  print('- Selection Sort:\n')
  print(f'-- Sorted List: \n{selectionSortWords}\n')
  print(f'-- Sorting Time: {selectionSortTime:.6f}\n\n')

  if(pySortTime < bubbleSortTime and pySortTime < selectionSortTime):
    print('wvwvwvw Winner: PySort wvwvwvw')
    return pySort
  
  elif(bubbleSortTime < pySortTime and bubbleSortTime < selectionSortTime):
    print('wvwvwvw Winner: Bubble Sort wvwvwvw')
    return bubbleSort
  
  elif(selectionSortTime < bubbleSortTime and selectionSortTime < pySortTime):
    print('wvwvwvw Winner: Selection Sort wvwvwvw')
    return selectionSort

words = list()

with open("./randomTextFile.txt", "r") as file:
  for i in file.read().split():
    words.append(i)

winnerSort = comparison(words)

winnerSort(words)

with open("./orderedWords.txt", "w+") as file:
  for i in words:
    file.write(i+'\n')

print('DONE')