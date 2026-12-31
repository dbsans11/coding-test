def solution(msg):
    idx_dict, answer, word = { chr(64+i) : i for i in range(1, 27) }, [], ""
    
    for w in msg:
        if word + w not in idx_dict:
            idx_dict[word + w] = len(idx_dict) + 1
            answer.append(idx_dict[word])
            word = w
        else:
            word += w
    
    return answer + [idx_dict[word]]