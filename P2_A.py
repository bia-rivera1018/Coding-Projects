import console_gfx #import the given file
#someone told me to put it before the main - so I am going to listen to them

#Part B
def to_hex_string(data):
    hex_nums="0123456789abcdef"
    result=""
    for number in data:
        result+=hex_nums[number]
    return result

def count_runs(flat_data):
    if not flat_data:
        return 0
    runs=1 #the amount of times a number is repeated in a sequence so one right after the other
    count=1 #
    for i in range(1,len(flat_data)):
        if flat_data[i] == flat_data[i-1] and count <15: #this is checks how many runs happens and if the sequence is under 15
            count+=1 #the amount of times the number is repeated so it increases
        else:
            runs+=1 #when a new number appears that is out of the count - the run increases
            count=1 #count resets becuase it is a new number to check if it repeats

def encode_rle(flat_data):
    if not flat_data:
        return [] #basically if not flat or it is not one single list - return an empty list
    encoded=[]
    count=1
    for i in range(1,len(flat_data)):
        if flat_data[i]==flat_data[i-1] and count<15:
            count+=1
        else: #the run ended as the value changed or the count passes 15
            encoded.extend([count,flat_data[i-1]]) #we must save it
            count =1 #the run starts over again with the value
    encoded.extend([count,flat_data[-1]]) #save the last run
    return encoded #this returns to the save identity written above

def get_decoded_length(rle_data): #this is the defined function of the data stored in pairs
    total=0 #this save the length to this identity
    for i in range (0,len(rle_data),2): #starts at beginning then goes to all items in list till it ends and skips by 2
        total+=len(rle_data[i]) #adds the item from the even position to the total
    return total #returns it to the identity to add it up

def decoded_rle(rle_data):
    decoded=[] #this is where the data will be returned to make a new list
    for i in range (0,len(rle_data),2): #kinda of like step 4
        count=rle_data[i] #how many times to repeate the vale
        value=rle_data[i+1] #the num to repeat
        decoded.extend([value]*count) #basically makes a list with the number or value repeated the number of count times

    return decoded

def string_to_data(data_string):
    result=[]
    for char in data_string: #go through every char in the string
        result.append(int(char,16))

def main():
    first_display=print("Welcome to the RLE image encoder!\n")
    print("Displaying Spectrum Image:")
    first_image=console_gfx.test_rainbow#prints rainbow thingy from directions (kinda of looks like a static tv
    console_gfx.display_image(first_image)
    print("")
    decoding_pic=None
    while True: #loops the menu
        print('''RLE Menu\n
--------
0. Exit
1. Load File
2. Load Test Image
3. Read RLE String
4. Read RLE Hex String
5. Read Data Hex String
6. Display Image
7. Display RLE String
8. Display Hex RLE Data
9. Display Hex Flat Data''')
        option=input("Select a Menu Option: ")
        file_choice=None
        if option=="0":
            print("") #part A
            break
        elif option=="1":
            file_choice=input("Enter name of file to load: ")
            decoding_pic=console_gfx.load_file(file_choice)
            print("File loaded.\n") #part A

        elif option=="2":
            decoding_pic=console_gfx.display_image(console_gfx.test_image)
            print("Test Image loaded.\n") #part A
        elif option=="6":
            console_gfx.display_image(decoding_pic) #part A
            print("")
if __name__ == '__main__':
    main()