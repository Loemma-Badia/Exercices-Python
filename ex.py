import math

def premier(p):
    n=int(math.sqrt(p))
    for i in range(2,n):
        if p % i == 0:
            print(p,i,"x",p//i,": false")
            break
    
    else:
        print(p,": true")
    print("fin de la fonction")

def main():
    premier(19)
    premier(12)

if __name__ == "__main__":
    main()