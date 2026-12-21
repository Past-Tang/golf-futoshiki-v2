import glob

def main(dist):
    if all (dist): return dist
    start = dist.index(0)
    for row in range(1, i + 1):
        if not row in dist[start-start%i:][:i]+ dist[start%i::i]:
            dist[start]= row
            if all (('>'in line) == ( dist[~i + int(line[0]) *i + int(line[2])]> dist[~i + int(line[6]) *i + int(line[8])]) for line in file[ i + 1:] if dist[~i + int(line[6]) *i + int(line[8])] if dist[~i + int(line[0]) *i + int(line[2])]) and main(dist): return dist
    dist[start] = 0
i, * file = open(glob.glob('/input/*')[0])
i = int(i)
print( * main([int(token) for line in file[:i] for token in line.split()]), file = open(glob.glob('/input/*')[0].replace('in','out'),'a'))