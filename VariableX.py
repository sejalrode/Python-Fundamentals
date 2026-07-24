def Display(*A):  #(* treated as variable no. of arguments) def Function_Name(* any variable name):
    print(type(A))
    print("Inside Display",A)
    
def main():
    Display(11,21,51,101)
    Display(11,21,51,101,111)
    Display(11,21,51)
    Display(11)
    Display()


if __name__ == "__main__":
    main()

'''
<class 'tuple'>
Inside Display (11, 21, 51, 101)
<class 'tuple'>
Inside Display (11, 21, 51, 101, 111)
<class 'tuple'>
Inside Display (11, 21, 51)
<class 'tuple'>
Inside Display (11,)
<class 'tuple'>
Inside Display ()
'''