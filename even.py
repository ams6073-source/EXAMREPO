def evenorodd(n):
    for i in n:
        if int(i) % 2 == 0:
            print("even")
        else:
            print("odd")
    

def main():
    n = input("pick a number: ")
    evenorodd(n)

if __name__ == "__main__":
    main()
    
            
            