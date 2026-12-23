def check(no):
    if no%3==0 and no%5==0:
        print("Divisible by 3 and 5")
        
        
    else:
        print("not divisibe")

def main():
    var=int(input("enetr the number"))
    check(var)
    
    
if __name__=="__main__":
    main()