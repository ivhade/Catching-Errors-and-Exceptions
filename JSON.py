"""JSON means Java Script Object Notation. It was initially created for Java Script"""
"""to write a file = json.dump()
    to read a file = json.load()
    to update a file = json.update()"""

with open("data_received.json", "w") as data_files:
    json.dump(new_data, data_files,  indent=4)

#read files
with open("data_received.json", "r") as data_files:
     json.load(data_files)
    

# update    
with open("data_received.json", "r") as data_files:
           data = json.load(data_files)
           data.update(new_data)

with open("data_received.json", "w") as data_files:
    json.dump(data, data_files,indent= 4)


""" with open("data_received.json", "w") as websites:
    json.dump(new_data, websites, indent=4)"""
# to read json.load(file name)
# don't forget to change write to read
"""to update a json file, we have to first load it, because we do not want to overwrite 
the previous data, then update, then dump i.e., we read, update and write in the new data """

"""I had to reopen the file here to create a space between each data received"""

""" we are using this cos we are wiping off entries for the new data"""

"""0,END is inbuilt, just means from the beginning till the end"""

""""we should write json data and make sure it has content before we update,
otherwise, we would get an error"""
