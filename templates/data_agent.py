"""CSV data agent using stdlib."""
import csv,collections
def count_by(path,column):
    with open(path,newline="") as f: return collections.Counter(r[column] for r in csv.DictReader(f))
if __name__=="__main__": print("Usage: count_by(file.csv, column)")
