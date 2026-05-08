def reverse_words(sentence): 
    words = sentence.split(' ') 
    reversed_words = [] 

    for i in range(len(words) - 1, -1,-1): 
        reversed_words.append(words[i]) 
    return ' '.join(reversed_words) 

print(reverse_words('QA Want Too Live')) # 'fun is QA'