"""imagine we are trying to open a non_existent file"""

try:
    file = open("a.txt")
    """here it doesn't find the file"""
    dic = {"key": "value"}
    print(dic["4"])
    """there will be no error despite key 4s non existence unless we call the file not found error"""
    """the file not found error enables it treat the files above as individual subjectsb"""
except FileNotFoundError:
    """here it creates the file, it could be a print statement or anything"""
    file = open("a.txt", "w")
    file.write("Test")
except KeyError as error_message :
    """we named key error as error message so it returns the non existent key """
    print(f"That key{error_message} does not exist")
    """this except catches the key error above """

else:
    """if the file in try exists ; then else will never be triggered """
    content = file.read()
    print(content)

finally:
    file.close()
    print("file was closed")

raise KeyError

"""raise can be used inside the other errors, if statements etc eg finallf
raise keyerror"""


